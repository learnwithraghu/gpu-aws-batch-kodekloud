# 06b — Set up AWS Batch GPU Resources for CLIP Scoring

In `06a`, you pushed the `kodefood-clip-scorer:latest` GPU container image to Amazon ECR. Now create the AWS Batch resources in **Asia Pacific (Tokyo) `ap-northeast-1`** that run it on **Spot NVIDIA T4 (`g4dn.xlarge`)** GPUs.

> **Important:** This guide creates a dedicated **`kodefood-clip-*`** stack. Do **not** modify or delete any `gpu-teaching-*` resources.

---

## 1. Create the IAM Job Role (`kodefood-clip-batch-job-role`)

Inside AWS Batch, there are two separate IAM roles:
- **`ecsInstanceRole`** (on the EC2 host): lets the host join ECS, pull images from ECR, and push logs to CloudWatch.
- **Job Role (`kodefood-clip-batch-job-role`)** (inside your container): grants `score_menu.py` least-privilege access to read dish photos and write `scores.json` in `kodefood-menu-uploads-kodekloud`.

1. Open **IAM** → **Roles** → **Create role**.
2. **Trusted entity type**: **AWS service**.
3. **Use case**: **Elastic Container Service** → select **Elastic Container Service Task** (`ecs-tasks.amazonaws.com`) → **Next**.
4. On **Add permissions**, click **Next** (we will attach an inline policy next).
5. **Role name**: **`kodefood-clip-batch-job-role`** → **Create role**.
6. Open **`kodefood-clip-batch-job-role`** → **Permissions** → **Add permissions** → **Create inline policy** → switch to **JSON** and paste [s3-policy.json](s3-policy.json):
   ```json
   {
     "Version": "2012-10-17",
     "Statement": [
       {
         "Effect": "Allow",
         "Action": "s3:ListBucket",
         "Resource": "arn:aws:s3:::kodefood-menu-uploads-kodekloud"
       },
       {
         "Effect": "Allow",
         "Action": [
           "s3:GetObject",
           "s3:PutObject"
         ],
         "Resource": "arn:aws:s3:::kodefood-menu-uploads-kodekloud/*"
       }
     ]
   }
   ```
7. **Next** → Policy name **`kodefood-clip-s3-access`** → **Create policy**.

*(Also verify `ecsInstanceRole` exists under **IAM → Roles** and `/aws/batch/job` exists under **CloudWatch → Log groups**.)*

---

## 2. Create the GPU Spot Compute Environment (`kodefood-clip-gpu-ce-spot`)

1. Set region to **Asia Pacific (Tokyo) `ap-northeast-1`**.
2. Open **AWS Batch** → **Environments** → **Create environment** → **Compute environment**.
3. **Compute environment configuration**:
   - **Platform**: **Amazon Elastic Compute Cloud (Amazon EC2)**
   - **Orchestration type**: **Managed**
   - **Name**: **`kodefood-clip-gpu-ce-spot`**
   - **Service role**: **`AWSServiceRoleForBatch`**
   - **Instance role**: **`ecsInstanceRole`**
   - Choose **Next**.
4. **Instance configuration**:
   - Toggle **Enable using Spot instances** **on**.
   - **Maximum % on-demand price**: leave empty (`100`% default).
   - **Minimum vCPUs**: **`0`** *(keeps idle cost at \$0 between jobs)*
   - **Desired vCPUs**: **`0`**
   - **Maximum vCPUs**: **`4`** *(one `g4dn.xlarge` at a time)*
   - **Allowed instance types**: clear defaults and pick **`g4dn.xlarge`** only (NVIDIA T4, 4 vCPUs, 16 GiB RAM).
   - **Allocation strategy**: **`SPOT_CAPACITY_OPTIMIZED`**
   - Expand **Additional configuration** → **EC2 configuration** → **Image type**: choose **Amazon Linux 2023 (GPU)** (`ECS_AL2023_NVIDIA`). Without the GPU AMI, containers cannot see the NVIDIA driver.
   - Choose **Next**.
5. **Network configuration**:
   - **VPC**: **`vpc-3f0b1a58`**
   - **Subnets**: keep only **`subnet-b560b3fd`** (auto-assigns public IP so the host can pull ECR)
   - **Security groups**: **`sg-bd00e4f5`**
   - Choose **Next**.
6. Review and choose **Create compute environment**. Wait until **Status** is **VALID** and **State** is **ENABLED**.

---

## 3. Create the Job Queue (`kodefood-clip-gpu-queue`)

1. **AWS Batch** → **Job queues** → **Create**.
2. **Orchestration type**: **Amazon Elastic Compute Cloud (Amazon EC2)**.
3. **Name**: **`kodefood-clip-gpu-queue`**
4. **Priority**: **`1`**
5. **Connected compute environments**: select **`kodefood-clip-gpu-ce-spot`** at order **`1`**.
6. Choose **Create job queue** and wait until **Status** is **VALID**.

---

## 4. Create the Job Definition (`kodefood-clip-scorer-job`)

1. **AWS Batch** → **Job definitions** → **Create**.
2. **General configuration**:
   - **Orchestration type**: **Amazon Elastic Compute Cloud (Amazon EC2)**
   - **Name**: **`kodefood-clip-scorer-job`**
   - **Job attempts**: **`1`** → **Next page**.
3. **Container configuration**:
   - **Image**: **`<account-id>.dkr.ecr.ap-northeast-1.amazonaws.com/kodefood-clip-scorer:latest`** *(replace `<account-id>` with your 12-digit AWS account ID from `aws sts get-caller-identity --query Account --output text`)*
   - **Command**:
     ```json
     ["python", "/app/score_menu.py"]
     ```
   - **Job role configuration** → **Job role**: select **`kodefood-clip-batch-job-role`**.
4. **Environment configuration**:
   - **vCPUs**: **`4`**
   - **Memory**: **`12288`** *(MiB — **never use `16384`**, because ECS reserves OS memory on `g4dn.xlarge` and 16384 MiB stays `RUNNABLE` forever)*
   - **Number of GPUs**: **`1`**
   - **Environment variables** (Add):
     - `S3_BUCKET` = `kodefood-menu-uploads-kodekloud`
     - `AWS_REGION` = `ap-northeast-1`
     - `PYTHONUNBUFFERED` = `1`
   - Choose **Next page**.
5. **Logging configuration**:
   - **Log driver**: **`awslogs`**
   - **Options**:
     - `awslogs-group` = `/aws/batch/job`
     - `awslogs-region` = `ap-northeast-1`
     - `awslogs-stream-prefix` = `kodefood-clip`
   - Choose **Next page** → **Create job definition**.

---

## 5. Run a Manual GPU Test Job & Inspect CloudWatch Logs

Before wiring the portal in `06c`, run one test job against any existing `uploads/<vendor-id>/` prefix in `kodefood-menu-uploads-kodekloud`:

### Option A: AWS Console
1. **AWS Batch** → **Jobs** → **Submit new job**.
2. **Name**: `kodefood-clip-manual-test` · **Job definition**: `kodefood-clip-scorer-job` · **Job queue**: `kodefood-clip-gpu-queue` → **Next page**.
3. Under **Container overrides** → **Environment variables**, add:
   - `S3_PREFIX` = `uploads/<vendor-id>/`
   - `VENDOR_ID` = `<vendor-id>`
4. **Next page** → **Submit**.

### Option B: AWS CLI (1 command)
```bash
aws batch submit-job \
  --region ap-northeast-1 \
  --job-name kodefood-clip-manual-test \
  --job-queue kodefood-clip-gpu-queue \
  --job-definition kodefood-clip-scorer-job \
  --container-overrides 'environment=[{name=S3_PREFIX,value=uploads/<vendor-id>/},{name=VENDOR_ID,value=<vendor-id>}]'
```

### Watch & inspect the GPU logs
1. Open **AWS Batch → Jobs → `kodefood-clip-gpu-queue`** and watch: `SUBMITTED → PENDING → RUNNABLE → STARTING → RUNNING → SUCCEEDED`.
   *(First cold start takes ~2–3 minutes while Batch provisions a Spot `g4dn.xlarge` and pulls the image.)*
2. Once **SUCCEEDED**, click the job → open **Log stream name** (in CloudWatch `/aws/batch/job`).
3. Point out these lines to students and compare with Section 05's CPU logs:
   - `[GPU CHECK] Device: CUDA | GPU: Tesla T4 (15.0 GB VRAM)`
   - `[MODEL]     openai/clip-vit-base-patch16 loaded on CUDA in ~1s` (pre-baked weights)
   - `[1/N] ... | S3: ...s | CUDA CLIP: 0.03s` (milliseconds per photo instead of seconds on CPU)
   - `[GPU RUN SUMMARY]` (`Total GPU CLIP`, `Peak GPU memory`, and `Results saved : s3://.../scores.json`)

---

## Troubleshooting

- **Job stays `RUNNABLE` for 5+ minutes**: Spot `g4dn.xlarge` capacity in `ap-northeast-1a` may be temporarily tight; wait or resubmit. Do not switch to On-Demand if G/VT On-Demand quota (`L-DB2E81BA`) is `0`.
- **`MISCONFIGURATION:JOB_RESOURCE_REQUIREMENT`**: Job definition asked for `16384` MiB instead of `12288` MiB. Register a new revision with `12288` MiB.
- **`AccessDenied` on S3**: Confirm `kodefood-clip-batch-job-role` is attached under **Job role** (not only Execution role) and `s3-policy.json` matches `kodefood-menu-uploads-kodekloud`.
- **No log stream in CloudWatch**: Confirm `/aws/batch/job` log group exists in `ap-northeast-1` and logging options use `awslogs`.

---

## Clean up (when the course is finished)

Delete only the `kodefood-clip-*` resources (in this order):
1. **AWS Batch → Job queues**: Disable `kodefood-clip-gpu-queue`, wait for `DISABLED`, then delete it.
2. **AWS Batch → Environments**: Disable `kodefood-clip-gpu-ce-spot`, wait for `DISABLED`, then delete it.
3. **AWS Batch → Job definitions**: Deregister `kodefood-clip-scorer-job` revisions.
4. *(Optional)* Delete ECR repository `kodefood-clip-scorer` and IAM role `kodefood-clip-batch-job-role`.

---

Next: [06c — Run the decoupled restaurant portal](../06c-restaurant-portal-batch/README.md).
