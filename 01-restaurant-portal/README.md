# Restaurant portal

This is the KodeFood back office. A restaurant adds dish photos, types the name of each photo, and sends the batch to the menu team. The team reviews the photos by hand and updates the customer menu within 24 hours.

Sample photos from the repo `images/` folder are baked into the Docker image, so run all Docker commands from the **repo root**. You can launch an EC2 instance in the AWS Console and run [`setup.sh`](setup.sh) (steps 1–2), or run Docker manually on your local machine (step 4).

---

## 1. Launch an EC2 instance in the AWS Console

Open the AWS Console in **Asia Pacific (Tokyo) `ap-northeast-1`** → **EC2 → Launch instance**, and configure:

| Setting | Value |
|---------|-------|
| **Name** | `kodefood-restaurant-portal` |
| **AMI** | **Amazon Linux 2023** (default x86_64 — includes EC2 Instance Connect) |
| **Instance type** | `t3.small` (or `t3.micro`) |
| **Key pair** | **Proceed without a key pair** (not needed for EC2 Instance Connect) |
| **VPC** | `vpc-3f0b1a58` |
| **Subnet** | `subnet-b560b3fd` (`ap-northeast-1a`) |
| **Auto-assign public IP** | **Enable** |
| **Security group** | Create new security group: `kodefood-restaurant-portal-sg` |
| **Inbound rule 1** | **SSH** (`TCP 22`), Source: `0.0.0.0/0` (for EC2 Instance Connect) |
| **Inbound rule 2** | **Custom TCP** (`8000`), Source: `0.0.0.0/0` (or **My IP**) |
| **Storage** | `20 GiB` `gp3` |

> **Important:** Do **not** modify `sg-bd00e4f5` — that default security group is shared by the AWS Batch compute environments.

Click **Launch instance**.

---

## 2. Connect via EC2 Instance Connect and run `setup.sh`

1. Go to **EC2 → Instances** and select **`kodefood-restaurant-portal`**.
2. Click **Connect** → **EC2 Instance Connect** → keep username **`ec2-user`** → click **Connect**.
3. Inside the browser terminal, download and run [`setup.sh`](setup.sh):

```bash
curl -fsSL https://raw.githubusercontent.com/learnwithraghu/gpu-aws-batch-kodekloud/main/01-restaurant-portal/setup.sh -o setup.sh
bash setup.sh
```

*(Note: downloading via the GitHub raw URL requires [`01-restaurant-portal/setup.sh`](setup.sh) to be pushed to `main`; otherwise copy-paste the contents of `01-restaurant-portal/setup.sh` directly into the EC2 terminal.)*

`setup.sh` automatically installs `git` and `docker`, enables and starts Docker, clones this repository into `~/gpu-aws-batch-kodekloud`, builds `kodefood-restaurant-portal:latest`, starts the container on port `8000`, and prints the portal URL (`http://<PUBLIC_IP>:8000`).

Open `http://<PUBLIC_IP>:8000` in your browser (use `http://`, not `https://`).

---

## 3. What to click

1. Pick a sample photo, or upload your own.
2. Write the name of that photo.
3. Choose **Add to this update**. Repeat for each dish.
4. Choose **Update our menu**.

The page then says someone from the menu team will review the photos and update the menu within 24 hours. **Start another update** clears the desk so you can run it again.

---

## 4. Manual Docker commands (local machine or rebuilding on EC2)

Run these commands from the **repo root** (`gpu-aws-batch-kodekloud/`).

### Clean up before building

Remove any old container, image, and dangling build cache before a clean rebuild (safe to run even if nothing exists yet):

```bash
docker rm -f kodefood-restaurant-portal 2>/dev/null || true
docker rmi -f kodefood-restaurant-portal:latest 2>/dev/null || true
docker builder prune -f
```

### Build the image

From the repo root:

```bash
docker build -f 01-restaurant-portal/Dockerfile -t kodefood-restaurant-portal:latest .
```

To force a completely fresh rebuild without layer caching:

```bash
docker build --no-cache -f 01-restaurant-portal/Dockerfile -t kodefood-restaurant-portal:latest .
```

### Run it

Detached in the background:

```bash
docker run -d --name kodefood-restaurant-portal -p 8000:8000 kodefood-restaurant-portal:latest
```

Or in the foreground (`--rm` removes the container when you stop it with `Ctrl+C`):

```bash
docker run --rm --name kodefood-restaurant-portal -p 8000:8000 kodefood-restaurant-portal:latest
```

Open http://127.0.0.1:8000 locally (or `http://<PUBLIC_IP>:8000` on EC2; if port `8000` is already in use, map another host port such as `-p 8080:8000`).

### Logs, stop, and cleanup

Follow container logs:

```bash
docker logs -f kodefood-restaurant-portal
```

Stop and remove the running container:

```bash
docker rm -f kodefood-restaurant-portal
```

Full cleanup (container and image):

```bash
docker rm -f kodefood-restaurant-portal 2>/dev/null || true
docker rmi -f kodefood-restaurant-portal:latest 2>/dev/null || true
```

---

## 5. Clean up EC2 resources (AWS Console)

When you finish testing on EC2, clean up from the AWS Console in **`ap-northeast-1`**:

1. **EC2 → Instances** → select **`kodefood-restaurant-portal`** → **Instance state → Terminate (delete) instance**.
2. Once terminated, go to **EC2 → Security Groups** → select **`kodefood-restaurant-portal-sg`** → **Actions → Delete security groups**.

Do **not** delete `sg-bd00e4f5` or any AWS Batch resources.
