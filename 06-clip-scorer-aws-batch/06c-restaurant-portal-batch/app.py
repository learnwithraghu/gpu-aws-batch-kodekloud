# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "flask>=3.0.0",
#     "boto3>=1.35.0",
# ]
# ///
"""KodeFood restaurant back office — decoupled from ML via S3 + AWS Batch GPU."""
from __future__ import annotations

import json
import mimetypes
import os
import re
import shutil
import signal
import time
import uuid
from pathlib import Path

import boto3
from botocore.exceptions import BotoCoreError, ClientError
from flask import Flask, flash, redirect, render_template, request, send_from_directory, url_for

BASE_DIR = Path(__file__).resolve().parent
SAMPLE_DIR = Path(os.environ.get("SAMPLE_DIR", str(BASE_DIR / "images")))
UPLOAD_DIR = Path(os.environ.get("UPLOAD_DIR", str(BASE_DIR / "uploads")))
MANIFEST_FILE = UPLOAD_DIR / "menu.json"
HOST = os.environ.get("HOST", "0.0.0.0")
PORT = int(os.environ.get("PORT", "8000"))
ALLOWED_EXT = {".jpg", ".jpeg", ".png", ".webp", ".gif"}

S3_BUCKET = os.environ.get("S3_BUCKET", "kodefood-menu-uploads-kodekloud")
S3_PREFIX = os.environ.get("S3_PREFIX", "uploads").strip("/")
AWS_REGION = os.environ.get("AWS_REGION") or os.environ.get("AWS_DEFAULT_REGION") or "ap-northeast-1"
BATCH_JOB_QUEUE = os.environ.get("BATCH_JOB_QUEUE", "kodefood-clip-gpu-queue")
BATCH_JOB_DEFINITION = os.environ.get("BATCH_JOB_DEFINITION", "kodefood-clip-scorer-job")
THRESHOLD = 8.0

s3_client = boto3.client("s3", region_name=AWS_REGION)
batch_client = boto3.client("batch", region_name=AWS_REGION)

SAMPLES = [
    {"id": "sample-1", "file": "grilled-salmon-bowl.jpg", "label": "Sample 1"},
    {"id": "sample-2", "file": "blurry-pasta-bowl.jpg", "label": "Sample 2"},
    {"id": "sample-3", "file": "margherita-pizza.jpg", "label": "Sample 3"},
]
SAMPLE_FILES = {item["id"]: item["file"] for item in SAMPLES}

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET", "kodefood-menu-desk")


def _load_state() -> dict:
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    if not MANIFEST_FILE.is_file():
        return {"submitted": False, "vendor_id": "", "job_id": "", "job_status": "", "s3_prefix": "", "items": []}
    try:
        data = json.loads(MANIFEST_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {"submitted": False, "vendor_id": "", "job_id": "", "job_status": "", "s3_prefix": "", "items": []}
    items = [e for e in data.get("items", []) if e.get("filename") and (UPLOAD_DIR / e["filename"]).is_file()]
    active = bool(data.get("submitted")) and bool(items)
    return {
        "submitted": active,
        "vendor_id": data.get("vendor_id", "") if active else "",
        "job_id": data.get("job_id", "") if active else "",
        "job_status": data.get("job_status", "") if active else "",
        "s3_prefix": data.get("s3_prefix", "") if active else "",
        "items": items,
    }


def _save_state(state: dict) -> None:
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    MANIFEST_FILE.write_text(json.dumps(state, indent=2), encoding="utf-8")


@app.route("/")
def index():
    state = _load_state()
    if state["submitted"] and state["job_id"] and state["job_status"] not in ("SUCCEEDED", "FAILED"):
        try:
            jobs = batch_client.describe_jobs(jobs=[state["job_id"]]).get("jobs", [])
            if jobs:
                state["job_status"] = jobs[0].get("status", state["job_status"])
            if state["job_status"] == "SUCCEEDED" and state["s3_prefix"]:
                results_key = f"{state['s3_prefix'].rstrip('/')}/scores.json"
                body = s3_client.get_object(Bucket=S3_BUCKET, Key=results_key)["Body"].read()
                by_key = {r["s3_key"]: r for r in json.loads(body).get("results", [])}
                for entry in state["items"]:
                    match = by_key.get(entry.get("s3_key", ""))
                    if match:
                        entry["score"] = match["score"]
                        entry["approved"] = match["approved"]
            _save_state(state)
        except (BotoCoreError, ClientError, json.JSONDecodeError):
            pass

    items = [{**e, "url": url_for("uploaded_file", filename=e["filename"])} for e in state["items"]]
    samples = [{**s, "url": url_for("sample_file", filename=s["file"])} for s in SAMPLES if (SAMPLE_DIR / s["file"]).is_file()]
    scored = any(e.get("score") is not None for e in items)
    approved_count = sum(1 for e in items if e.get("approved"))
    return render_template(
        "index.html",
        items=items,
        submitted=state["submitted"],
        vendor_id=state["vendor_id"],
        job_id=state["job_id"],
        job_status=state["job_status"],
        scored=scored,
        samples=samples,
        threshold=THRESHOLD,
        approved_count=approved_count,
        rejected_count=len(items) - approved_count,
    )


@app.route("/add", methods=["POST"])
def add_dish():
    state = _load_state()
    if state["submitted"]:
        flash("This update has already been submitted. Start another update to add more photos.", "error")
        return redirect(url_for("index"))

    name = (request.form.get("item_name") or "").strip()
    sample_id = (request.form.get("sample_id") or "").strip()
    upload = request.files.get("photo")
    has_upload = bool(upload and upload.filename)

    if not name:
        flash("Write the name of the photo before you add it.", "error")
        return redirect(url_for("index"))
    if not has_upload and sample_id not in SAMPLE_FILES:
        flash("Choose a photo, or pick one of the sample photos.", "error")
        return redirect(url_for("index"))

    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")[:40]
    suffix = uuid.uuid4().hex[:8]
    if has_upload:
        ext = Path(upload.filename).suffix.lower()
        if ext not in ALLOWED_EXT:
            flash("Use a JPG, PNG, WEBP, or GIF photo.", "error")
            return redirect(url_for("index"))
        filename = f"{slug}-{suffix}{ext}" if slug else f"{suffix}{ext}"
        upload.save(UPLOAD_DIR / filename)
    else:
        source = SAMPLE_DIR / SAMPLE_FILES[sample_id]
        if not source.is_file():
            flash("That sample photo is missing from the images folder.", "error")
            return redirect(url_for("index"))
        filename = f"{slug}-{suffix}{source.suffix.lower()}" if slug else f"{suffix}{source.suffix.lower()}"
        shutil.copy2(source, UPLOAD_DIR / filename)

    state["items"].append({"id": uuid.uuid4().hex[:8], "name": name, "filename": filename, "s3_key": "", "score": None, "approved": None})
    _save_state(state)
    return redirect(url_for("index"))


@app.route("/remove/<item_id>", methods=["POST"])
def remove_dish(item_id: str):
    state = _load_state()
    if state["submitted"]:
        return redirect(url_for("index"))
    kept = []
    for entry in state["items"]:
        if entry["id"] == item_id:
            (UPLOAD_DIR / entry["filename"]).unlink(missing_ok=True)
        else:
            kept.append(entry)
    state["items"] = kept
    _save_state(state)
    return redirect(url_for("index"))


@app.route("/update-menu", methods=["POST"])
def update_menu():
    state = _load_state()
    if state["submitted"] or not state["items"]:
        if not state["items"]:
            flash("Add at least one photo and its name before you update the menu.", "error")
        return redirect(url_for("index"))

    vendor_id = re.sub(r"[^a-z0-9_-]+", "-", (request.form.get("vendor_id") or "").strip().lower()).strip("-_")[:50]
    if not vendor_id:
        flash("Enter a Vendor ID before you update the menu.", "error")
        return redirect(url_for("index"))

    batch_id = uuid.uuid4().hex[:8]
    batch_prefix = f"{S3_PREFIX}/{vendor_id}/{batch_id}/" if S3_PREFIX else f"{vendor_id}/{batch_id}/"
    uploaded_keys: list[str] = []
    t0 = time.perf_counter()

    try:
        for entry in state["items"]:
            local_path = UPLOAD_DIR / entry["filename"]
            s3_key = f"{batch_prefix}{entry['filename']}"
            content_type, _ = mimetypes.guess_type(local_path.name)
            meta = {"vendor-id": vendor_id}
            ascii_name = entry["name"].encode("ascii", "ignore").decode("ascii").strip()
            if ascii_name:
                meta["item-name"] = ascii_name
            s3_client.upload_file(str(local_path), S3_BUCKET, s3_key, ExtraArgs={"ContentType": content_type or "application/octet-stream", "Metadata": meta})
            uploaded_keys.append(s3_key)
            entry["s3_key"] = s3_key

        job = batch_client.submit_job(
            jobName=f"kodefood-clip-{vendor_id}-{batch_id}",
            jobQueue=BATCH_JOB_QUEUE,
            jobDefinition=BATCH_JOB_DEFINITION,
            containerOverrides={
                "environment": [
                    {"name": "S3_BUCKET", "value": S3_BUCKET},
                    {"name": "S3_PREFIX", "value": batch_prefix},
                    {"name": "VENDOR_ID", "value": vendor_id},
                ]
            },
        )
    except (BotoCoreError, ClientError) as exc:
        for key in uploaded_keys:
            try:
                s3_client.delete_object(Bucket=S3_BUCKET, Key=key)
            except (BotoCoreError, ClientError):
                pass
        flash(f"Could not submit your menu update to AWS Batch: {exc}", "error")
        return redirect(url_for("index"))

    elapsed_s = time.perf_counter() - t0
    job_id = job["jobId"]
    print("=" * 68, flush=True)
    print(f"[PORTAL]    Uploaded {len(uploaded_keys)} photos -> s3://{S3_BUCKET}/{batch_prefix}", flush=True)
    print(f"[BATCH]     Submitted GPU job {job_id} -> {BATCH_JOB_QUEUE} ({BATCH_JOB_DEFINITION})", flush=True)
    print(f"[HTTP]      Request returned in {elapsed_s:.2f}s (ML inference offloaded from web server)", flush=True)
    print("=" * 68, flush=True)

    state["vendor_id"] = vendor_id
    state["job_id"] = job_id
    state["job_status"] = "SUBMITTED"
    state["s3_prefix"] = batch_prefix
    state["submitted"] = True
    _save_state(state)
    return redirect(url_for("index"))


@app.route("/reset", methods=["POST"])
def reset():
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    for path in UPLOAD_DIR.iterdir():
        if path.is_file() and path.name != ".gitkeep":
            path.unlink()
    return redirect(url_for("index"))


@app.route("/uploads/<path:filename>")
def uploaded_file(filename: str):
    return send_from_directory(UPLOAD_DIR, Path(filename).name)


@app.route("/samples/<path:filename>")
def sample_file(filename: str):
    safe = Path(filename).name
    if safe not in {item["file"] for item in SAMPLES}:
        return ("Not found", 404)
    return send_from_directory(SAMPLE_DIR, safe)


def _stop(*_: object) -> None:
    raise SystemExit(0)


if __name__ == "__main__":
    signal.signal(signal.SIGTERM, _stop)
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    print(f"KodeFood menu portal (AWS Batch GPU) — http://127.0.0.1:{PORT}", flush=True)
    print(f"[CONFIG] S3: s3://{S3_BUCKET}/{S3_PREFIX}/ | Queue: {BATCH_JOB_QUEUE} | JobDef: {BATCH_JOB_DEFINITION}", flush=True)
    app.run(host=HOST, port=PORT, debug=False)
