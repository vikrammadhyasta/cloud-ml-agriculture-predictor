flowchart TD
    A[Local Ubuntu VM<br/>ML Training<br/>Scikit-Learn] --> B[Export Model Coefficients<br/>model.json]
    B --> C[Amazon S3<br/>Model Storage]
    C --> D[AWS Lambda<br/>Serverless Inference]
    D --> E[AWS API Gateway<br/>REST API /predict]
    E --> F[Client<br/>curl / Postman / Frontend]

    D --> G[AWS CloudWatch<br/>Logs & Metrics]
    E --> G
