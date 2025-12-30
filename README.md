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

## **🧰 Tech Stack**

### **🤖 Machine Learning**
- Python  
- Pandas  
- Scikit-Learn  
- Linear Regression  

---

### **☁️ Cloud & DevOps**
- AWS Lambda  
- AWS API Gateway (REST)  
- Amazon S3  
- AWS IAM  
- AWS CloudWatch  
- AWS CLI  
- Serverless Architecture  

---

### **🛠️ Tools & Operating System**
- Ubuntu (VMware)  
- Git  
- GitHub  
- curl  
<h2><strong>🧰 Tech Stack</strong></h2>

<h3><strong>🤖 Machine Learning</strong></h3>

