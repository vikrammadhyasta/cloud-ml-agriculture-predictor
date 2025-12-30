 Problem Statement
Farmers and agri-businesses need quick predictions of crop yield based on environmental conditions.

This platform predicts crop yield using:

Rainfall

Temperature

Humidity

Soil pH

The prediction is exposed as a REST API that can be consumed by:

Web apps

Mobile apps

Other services

🏗️ Architecture Overview
java
Copy code
Local Machine (Ubuntu VM)
│
├── Train ML Model (Scikit-Learn)
├── Export model coefficients (JSON)
│
↓
Amazon S3
│  └── model.json
│
↓
AWS Lambda (Python)
│  └── Pure Python inference (no heavy ML libraries)
│
↓
API Gateway (REST API)
│  └── POST /predict
│
↓
Client (curl / Postman / Frontend)
🛠️ Tech Stack
Machine Learning
Python

Pandas

Scikit-Learn (Linear Regression)

Cloud & DevOps
AWS Lambda

AWS API Gateway (REST)

Amazon S3

AWS CloudWatch

IAM (least-privilege roles)

Git & GitHub

OS & Tools
Ubuntu (VMware)

AWS CLI

curl

🔐 Security & Best Practices
❌ No AWS credentials committed to GitHub

✅ .gitignore enforced

✅ IAM roles used for Lambda

✅ Secrets rotated after accidental exposure (real-world practice)

✅ HTTPS enforced via API Gateway

💰 Cost Optimization (Very Important)
This project is designed to avoid all common AWS billing traps.

Service	Cost Strategy
EC2	❌ Not used
SageMaker	❌ Not used
Lambda	Free tier (1M requests/month)
API Gateway	Free tier (1M calls/month)
S3	Few KBs (< 1 MB)
CloudWatch	Basic logs only

👉 Nothing runs 24/7 → No need to stop anything

🚀 How It Works (Step-by-Step)
1️⃣ Model Training (Local)
Dataset prepared locally

Linear Regression model trained

Model saved as model.joblib

2️⃣ Deployment Optimization
Extracted model coefficients

Converted model to lightweight model.json

Avoided Lambda size limits (50 MB)

3️⃣ Cloud Deployment
Model stored in S3

Lambda loads coefficients at runtime

Prediction done using pure Python math

4️⃣ API Exposure
REST API created using API Gateway

Public endpoint: POST /predict

5️⃣ Monitoring
Lambda logs → CloudWatch

API metrics → CloudWatch

📡 API Usage
Endpoint
bash
Copy code
POST /predict
Request (JSON)
json
Copy code
{
  "rainfall": 250,
  "temperature": 28,
  "humidity": 75,
  "ph": 6.6
}
Response (JSON)
json
Copy code
{
  "predicted_yield": 3.9
}
🧪 Test Using curl
bash
Copy code
curl -X POST https://<API_ID>.execute-api.ap-south-1.amazonaws.com/prod/predict \
-H "Content-Type: application/json" \
-d '{"rainfall":250,"temperature":28,"humidity":75,"ph":6.6}'
📂 Project Structure
graphql
Copy code
ml-agriculture-project/
│
├── crop_data.csv        # Training dataset
├── train.py             # Model training script
├── export_model.py      # Extracts coefficients to JSON
├── model.json           # Lightweight model for Lambda
├── .gitignore           # Security & hygiene
└── README.md            # Project documentation
