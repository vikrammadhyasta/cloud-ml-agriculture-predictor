 architecture_overview: |
    **🏗️ Architecture Overview**
    
    Local Ubuntu VM
      → Train ML model (Scikit-Learn)
      → Extract model coefficients
    
    Amazon S3
      → Stores lightweight model.json
    
    AWS Lambda
      → Loads model from S3
      → Performs inference using pure Python math
    
    API Gateway
      → Exposes POST /predict endpoint
    
    CloudWatch
      → Logs & metrics for debugging

  architecture_diagram_mermaid: |
    ```mermaid
    flowchart LR
        A[Local Ubuntu VM<br/>ML Training] --> B[Extract Coefficients]
        B --> C[Amazon S3<br/>model.json]
        C --> D[AWS Lambda<br/>Serverless Inference]
        D --> E[API Gateway<br/>POST /predict]
        E --> F[Client<br/>curl / Postman]
        D --> G[CloudWatch Logs]
        E --> G
    ```

  tech_stack: |
    **🛠️ Tech Stack Used**
    
    **Machine Learning**
    - Python
    - Pandas
    - Scikit-Learn (Linear Regression)
    
    **Cloud & DevOps**
    - AWS Lambda
    - API Gateway (REST)
    - Amazon S3
    - IAM (Least Privilege)
    - CloudWatch
    
    **Tools**
    - Ubuntu (VMware)
    - AWS CLI
    - Git & GitHub
    - curl
