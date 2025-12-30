# 🌾 Cloud ML Agriculture Predictor

A **cloud-based machine learning project** that demonstrates how a trained ML model can be deployed using **serverless AWS services** to provide real-time agricultural predictions.

This project focuses on **lightweight inference**, **cost efficiency**, and **scalability**, making it ideal for cloud-native ML deployments.

---

## ✨ Features

- **Machine Learning Model** — Trained locally using Scikit-Learn  
- **Lightweight Deployment** — Model exported as JSON (no heavy ML libraries)  
- **Serverless Architecture** — AWS Lambda–based inference  
- **REST API** — Prediction endpoint exposed via API Gateway  
- **Cloud Storage** — Model stored securely in Amazon S3  
- **Monitoring** — Logs and metrics via AWS CloudWatch  

---

## 🏗️ Architecture

### Cloud-Based ML Inference Flow

```text
Local Ubuntu VM
  ├── Train ML model using Python & Scikit-Learn
  ├── Export trained coefficients
  └── Save lightweight model.json

Amazon S3
  └── Stores model.json

AWS Lambda
  ├── Loads model from S3
  ├── Performs inference using pure Python math
  └── Optimized for Lambda execution limits

AWS API Gateway (REST)
  └── POST /predict

Client
  └── curl / Postman / UI
```

**Monitoring & Logs** → AWS CloudWatch  
**Security & Access** → AWS IAM  

---

## 🧰 Tech Stack

### 🤖 Machine Learning
- Python  
- Pandas  
- Scikit-Learn  
- Linear Regression  

### ☁️ Cloud & DevOps
- AWS Lambda  
- AWS API Gateway (REST)  
- Amazon S3  
- AWS IAM  
- AWS CloudWatch  
- AWS CLI  
- Serverless Architecture  

### 🛠️ Tools & Operating System
- Ubuntu (VMware)  
- Git  
- GitHub  
- curl  

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+  
- pip  
- AWS Account  
- AWS CLI configured  

---

### Installation

Clone the repository:

```bash
git clone https://github.com/vikrammadhyasta/cloud-ml-agriculture-predictor.git
cd cloud-ml-agriculture-predictor
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🛠️ Usage

Train the model locally and export coefficients:

```bash
python src/train_model.py
```

Invoke the deployed API:

```bash
curl -X POST https://<api-id>.execute-api.<region>.amazonaws.com/predict \
     -H "Content-Type: application/json" \
     -d '{"input":[...]}'
```

---

## 🔐 Security & Best Practices

- **IAM Roles** — Least-privilege access for Lambda and S3  
- **Private S3 Bucket** — Model access restricted to Lambda  
- **HTTPS API Gateway** — Secure data transmission  
- **CloudWatch Logs** — Error tracking and observability  

---

## 📌 Use Cases

- Agricultural prediction systems  
- Cloud-based ML inference demos    
- Serverless ML experimentation  

---

