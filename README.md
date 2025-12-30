## 🏗️ Architecture Overview

```text
Local Ubuntu VM
  ├── Train ML model using Python & Scikit-Learn
  ├── Export trained model coefficients
  └── Save model in lightweight JSON format (model.json)

Amazon S3
  ├── Stores optimized ML model file (model.json)
  └── Acts as model storage for cloud inference

AWS Lambda
  ├── Loads model coefficients from S3
  ├── Performs inference using pure Python math
  ├── No heavy ML libraries
  └── Optimized for Lambda memory & execution limits

AWS API Gateway
  ├── Exposes REST endpoint: POST /predict
  ├── Handles HTTPS requests
  └── Routes requests to Lambda

AWS CloudWatch
  ├── Logs Lambda execution
  ├── Tracks API metrics
  └── Captures errors & performance data

## 🏗️ System Architecture Diagram

```text
+----------------------+
|  Local Ubuntu VM     |
|----------------------|
| Train ML Model       |
| Scikit-Learn         |
| Export Coefficients  |
+----------+-----------+
           |
           v
+----------------------+
| Amazon S3            |
|----------------------|
| model.json           |
+----------+-----------+
           |
           v
+----------------------+
| AWS Lambda           |
|----------------------|
| Python Inference     |
| Pure Math Execution  |
+----------+-----------+
           |
           v
+----------------------+
| API Gateway (REST)   |
|----------------------|
| POST /predict        |
+----------+-----------+
           |
           v
+----------------------+
| Client               |
| curl / Postman / UI  |
+----------------------+

Monitoring & Logs  → AWS CloudWatch
Security           → IAM Roles
