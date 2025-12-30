project:
  name: "Cloud-Based Predictive Analytics Platform"
  domain: "Agriculture"
  type: "Serverless Machine Learning Application"
  cloud_provider: "AWS"
  cost_model: "AWS Free Tier (Zero Idle Cost)"

summary: |
  A production-style, serverless Machine Learning prediction platform built on AWS.
  The project demonstrates end-to-end ML deployment using AWS Lambda, API Gateway,
  Amazon S3, IAM, and CloudWatch with strong focus on cost optimization, security,
  and real-world DevOps best practices.

  The system predicts agricultural crop yield based on environmental inputs and
  exposes the prediction as a REST API.

ats_keywords:
  - Cloud Computing
  - AWS
  - DevOps
  - MLOps
  - Serverless Architecture
  - Machine Learning Deployment
  - REST API
  - AWS Lambda
  - API Gateway
  - Amazon S3
  - IAM
  - CloudWatch
  - Python
  - Scikit-Learn
  - Cost Optimization
  - Security Best Practices
  - Git
  - GitHub
  - Linux
  - CI/CD Ready

problem_statement: |
  Farmers and agri-businesses require fast and reliable crop yield predictions
  based on environmental conditions. Traditional systems are expensive and
  difficult to scale.

  This project solves the problem by using a serverless cloud-native architecture
  that provides predictions via a secure REST API with zero idle cost.

architecture_overview: |
  Local Ubuntu VM
    - Train ML model using Python and Scikit-Learn
    - Export model coefficients into a lightweight JSON format

  Amazon S3
    - Stores optimized model file (model.json)

  AWS Lambda
    - Loads model coefficients from S3
    - Performs inference using pure Python math
    - No heavy ML libraries (optimized for Lambda limits)

  AWS API Gateway
    - Exposes REST endpoint POST /predict
    - Handles HTTPS and request routing

  AWS CloudWatch
    - Logs Lambda execution
    - Tracks API metrics and errors

architecture_diagram_ascii: |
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

  Monitoring & Logs -> AWS CloudWatch
  Security -> IAM Roles

architecture_diagram_mermaid: |
  flowchart TD
      A[Local Ubuntu VM<br/>ML Training<br/>Scikit-Learn] --> B[Export Model Coefficients<br/>model.json]
      B --> C[Amazon S3<br/>Model Storage]
      C --> D[AWS Lambda<br/>Serverless Inference]
      D --> E[AWS API Gateway<br/>REST API /predict]
      E --> F[Client<br/>curl / Postman / Frontend]
      D --> G[AWS CloudWatch<br/>Logs & Metrics]
      E --> G

tech_stack:
  machine_learning:
    - Python
    - Pandas
    - Scikit-Learn
    - Linear Regression

  cloud_and_devops:
    - AWS Lambda
    - AWS API Gateway (REST)
    - Amazon S3
    - AWS IAM
    - AWS CloudWatch
    - AWS CLI
    - Serverless Architecture

  tools_and_os:
    - Ubuntu (VMware)
    - Git
    - GitHub
    - curl

security_practices: |
  - No AWS credentials stored in source code or GitHub
  - GitHub Push Protection used to block secrets
  - IAM roles with least-privilege access
  - HTTPS enforced via API Gateway (TLS)
  - AWS access keys rotated after exposure (real-world incident handling)

cost_optimization: |
  The project avoids all always-on infrastructure:
  - No EC2 instances
  - No SageMaker training jobs or endpoints
  - Fully serverless (pay-per-request)

  There are no running resources, so nothing needs to be stopped to save cost.
  The project remains safely within AWS Free Tier limits.

api_specification:
  endpoint: "POST /predict"
  request_body_example: |
    {
      "rainfall": 250,
      "temperature": 28,
      "humidity": 75,
      "ph": 6.6
    }
  response_example: |
    {
      "predicted_yield": 3.9
    }

testing_example: |
  curl -X POST https://<API_ID>.execute-api.ap-south-1.amazonaws.com/prod/predict \
  -H "Content-Type: application/json" \
  -d '{"rainfall":250,"temperature":28,"humidity":75,"ph":6.6}'

project_structure: |
  ml-agriculture-project/
  ├── crop_data.csv        # Dataset
  ├── train.py             # ML training script
  ├── export_model.py      # Model optimization for Lambda
  ├── model.json           # Lightweight model stored in S3
  ├── .gitignore           # Security and hygiene
  └── README.yml           # Project documentation (this file)

key_learnings:
  - End-to-end ML deployment on AWS
  - Serverless cloud architecture design
  - Cost optimization using AWS Free Tier
  - Secure credential handling and remediation
  - Debugging using CloudWatch logs and metrics
  - GitHub secret scanning and push protection

interview_ready_summary: |
  I built a fully serverless ML prediction platform on AWS where the model is
  trained locally, optimized for deployment by extracting coefficients, stored
  in Amazon S3, served using AWS Lambda, exposed through API Gateway as a REST API,
  and monitored using CloudWatch — all within AWS Free Tier.

future_enhancements:
  - Authentication using Amazon Cognito or API Keys
  - CI/CD using GitHub Actions
  - Model versioning in S3
  - Advanced ML models
  - Frontend dashboard
  - Infrastructure as Code using Terraform

author:
  name: "Vikram Madyasta"
  role: "Aspiring Cloud / DevOps / MLOps Engineer"
  philosophy: "Build secure, scalable, and cost-efficient cloud systems"
