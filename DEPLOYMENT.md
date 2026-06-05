# Cloud Deployment Guide: Google Cloud Run
This document oulties the strategy and step-by-step process for deploying the FastAPI Application to Google Cloud Platform (GCP) using **Google Cloud Run**.

---

## Architecture Overview
Google Cloud Run is a fully managed, serverless compute platform that automatically scales stateless containers.


---

## Prerequisities
1. **Google Cloud Account** with an active project.
2. **Google Cloud CLI (`gcloud`)** installed and initialised locally.
3. **Docker** installed locally. (optional, if building images locally)

---

## Step 1: Prepare Configuration Files
These two files must be present in the root directory.
### `requirements.txt`
```text
fastapi>=0.136.3
pydantic>=2.13.4
uvicorn>=0.48.0
```

### `Dockerfile`
```Dockerfile
FROM python:3.11-slim

# Environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Generic working directory
WORKDIR /workspace

# Install dependencies
COPY requirements.txt
RUN pip install --no-cache-dir --upgrade -r requirements.txt

# Copy the application code and initial JSON data
COPY app/ ./app/

# Expose the default port for Cloud Run
EXPOSE 8080

# Run FastAPI
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]
```

## Step 2: Deployment
1. Authenticate with Google Cloud
In your terminal:
```bash
gcloud auth login
```
2. Set active project.
Replace `YOUR_PROJECT_ID` with an actual GCP project identifier:
```bash
gcloud config set project YOUR_PROJECT_ID
```
3. Enable required Google APIs
Enable the Cloud Run and Cloud Build APIs:
```bash
gcloud services enable run.googleapis.com build.googleapis.com
```
4. Deploy to Cloud Run
Run this command from the root directory:
```bash
glcoud run deploy backend-app \
    --source . \
    --region asia-southeast1 \
    --allow-unauthenticated
```
- `backend-app`: This is the designated service name for the deployment.
- `--source .`: This instructs GCP to package the current directory using the `Dockerfile`
- `--region asia-southeast1`: This deploys the service to the Singapore region to reduce latency.
- `--allow-unauthenticated`: It makes the endpoint publicly available over the internet.

Once the deployment completes, the terminal will output a secure, public HTTPS Service URL (e.g., `https://backend-app-xxxxxx-as.a.run.app`).

## Step 3: Verifying the Live Endpoints
1. Test Fetching All Items (GET)
```bash
curl https://YOUR_SERVICE_URL/items
```
2. Test Input Validation / Adding an Item (POST)
```bash
curl -X POST https://YOUR_SERVICE_URL/items/ \
    -H "Content-Type: application/json" \
    -d '{"id": "8", "name": "Durian", "price": 5.5}'
```
3. Review Cloud Logs
All logs captured by the `logging` library in `main.py` are automatically forwarded to Cloud Logging (`Cloud Run > Services > backend-app > Logs`).

### Verification via OpenAPI Documentation
Access and test the live endpoints directly via a web browser at: `https://YOUR_SERVICE_URL/docs`.