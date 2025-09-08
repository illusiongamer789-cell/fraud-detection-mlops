# Production MLOps Pipeline for Fraud Detection

This project contains the complete source code and configuration for an automated MLOps pipeline on Google Cloud Platform (GCP) to train and deploy a fraud detection model.

## Project Overview

The goal of this project is to automate the machine learning lifecycle using MLOps best practices. The pipeline is triggered by a push to the `main` branch, which then automatically builds, trains, and prepares the model for deployment.

### Pipeline Stages

1. **CI/CD Trigger (GitHub Actions):** A workflow is automatically triggered on a push to the `main` branch.
2. **Containerize (Docker):** The Python training application is containerized into a Docker image.
3. **Push to Registry (Artifact Registry):** The Docker image is pushed to Google Artifact Registry for versioning and storage.
4. **Automated Training (Vertex AI):** A custom training job is submitted to GCP's Vertex AI using the newly created container. The script uses Scikit-learn to train a simple fraud detection model.
5. **Experiment Tracking (MLflow):** Model parameters, code versions, and performance metrics are logged to MLflow for tracking and reproducibility. (Note: Requires a running MLflow tracking server).
6. **Model Deployment (Vertex AI Endpoint):** Once trained, the model can be deployed to a Vertex AI Endpoint to serve real-time fraud predictions. (This step is manually triggered for safety in this template).

## File Structure

```
.
â”œâ”€â”€ .github/workflows/main.yml  # GitHub Actions workflow definition
â”œâ”€â”€ src/
â”‚   â”œâ”€â”€ train.py                # Python script for model training
â”‚   â””â”€â”€ ...                     # Other source code (e.g., data preprocessing)
â”œâ”€â”€ Dockerfile                  # Docker configuration to containerize the app
â”œâ”€â”€ requirements.txt            # Python dependencies
â””â”€â”€ README.md                   # This file
```

## Setup Instructions

### 1. Prerequisites
* A Google Cloud Project with billing enabled.
* A GitHub repository to host the code.
* [Google Cloud SDK](https://cloud.google.com/sdk/docs/install) installed and configured.

### 2. Enable GCP Services
Enable the following APIs in your GCP project:
* Artifact Registry API (`artifactregistry.googleapis.com`)
* Vertex AI API (`aiplatform.googleapis.com`)
* Cloud Build API (`cloudbuild.googleapis.com`)

### 3. Set up Artifact Registry
Create a Docker repository in Artifact Registry to store your container images.
```bash
gcloud artifacts repositories create fraud-detection-repo `
    --repository-format=docker `
    --location=us-central1 `
    --description="Docker repository for fraud detection models"
```

### 4. Configure GitHub Actions Secrets
In your GitHub repository, go to `Settings > Secrets and variables > Actions` and add the following secrets:
* `GCP_PROJECT_ID`: Your Google Cloud Project ID.
* `GCP_SA_KEY`: The JSON service account key for a GCP service account with `Vertex AI User` and `Artifact Registry Writer` roles. Generate this key from the GCP Console (`IAM & Admin > Service Accounts`). **Store this securely!**
* `GCP_ARTIFACT_REGISTRY`: The full path to your Artifact Registry repo (e.g., `us-central1-docker.pkg.dev/your-project-id/fraud-detection-repo`).

### 5. Running the Pipeline
Once the secrets are configured, simply push your code to the `main` branch of your GitHub repository.
```bash
git push origin main
```
This will trigger the GitHub Actions workflow defined in `.github/workflows/main.yml`, and you can monitor the progress directly from the "Actions" tab in GitHub.
