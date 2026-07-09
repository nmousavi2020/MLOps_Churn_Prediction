# Customer Churn Prediction - MLOps Project

Developed by **Naeim Mousavi**

© 2026 Naeim Mousavi. This project is created as a personal MLOps portfolio project to demonstrate an end-to-end machine learning deployment workflow.

---
# Contact

For questions, collaboration opportunities, or discussions regarding adoption and commercial use, please contact:

**Naeim Mousavi**  
Complutense University of Madrid, Spain  

Email: mousavi_naeim@yahoo.com

---
# License

This project is available for educational and portfolio demonstration purposes.

For commercial use, redistribution, or licensing inquiries, please contact the author.
---


## Overview

This project simulates a real-world customer churn prediction system and demonstrates the complete machine learning lifecycle, from data preparation and model development to API deployment and container orchestration.

This project demonstrates a complete machine learning lifecycle:

```
Data Generation
        |
        ↓
Data Preprocessing
        |
        ↓
Model Training
        |
        ↓
MLflow Experiment Tracking
        |
        ↓
FastAPI Model Deployment
        |
        ↓
Docker Containerization
        |
        ↓
Kubernetes Deployment
        |
        ↓
API Testing
```

The goal is to build a production-style machine learning pipeline from data preparation to model serving.

---

# Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- MLflow
- FastAPI
- Docker
- Kubernetes
- Pytest

---

# Project Structure

```
MLOps_Churn_Prediction/

│
├── data/
│   ├── churn.csv
│   └── processed/
│       ├── X_train.csv
│       ├── X_test.csv
│       ├── y_train.csv
│       └── y_test.csv
│
├── models/
│   └── model.pkl
│
├── plots/
│   ├── churn_distribution.png
│   ├── age_distribution.png
│   ├── charges_vs_churn.png
│   ├── correlation_heatmap.png
│   ├── confusion_matrix.png
│   ├── roc_curve.png
│   ├── feature_importance.png
│   └── model_comparison.png
│
├── notebooks/
│   ├── 01.data_generation.ipynb
│   ├── 02.processing.ipynb
│   └── 03.model_training_mlflow.ipynb
│
├── src/
│   ├── api.py
│   └── __init__.py
│
├── tests/
│   └── test_api.py
│
├── k8s/
│   ├── deployment.yaml
│   └── service.yaml
│
├── Dockerfile
├── requirements.txt
├── pytest.ini
└── README.md
```

---

# Dataset

A synthetic customer churn dataset was generated for this project.

## Features

- Age
- Tenure months
- Monthly charges
- Total charges
- Contract type
- Internet service
- Payment method
- Support calls
- Late payments

## Target

```
No  → 0

Yes → 1
```

---

# Machine Learning Pipeline

## Data Preprocessing

The preprocessing workflow includes:

- Loading customer data
- Handling missing values
- Encoding categorical variables
- Splitting data into training and testing sets

Dataset split:

```
Training: 80%

Testing: 20%
```

---

# Model Training

Two classification models were evaluated.

## Logistic Regression

Performance:

```
Accuracy: 0.80

F1 Score: 0.81

ROC-AUC: 0.80
```

---

## XGBoost

The final deployment model is an XGBoost pipeline.

Model architecture:

```
Input Data

↓

OneHotEncoder

↓

XGBoost Classifier

↓

Prediction
```

Saved model:

```
models/model.pkl
```

---

# MLflow Experiment Tracking

MLflow was used for experiment tracking.

Experiment name:

```
Churn_Prediction
```

Tracked information:

- Model parameters
- Accuracy
- F1 Score
- ROC-AUC
- Model artifacts

---

# Model Evaluation

The following evaluation plots were generated:

- Churn distribution
- Age distribution
- Monthly charges vs churn
- Feature correlation heatmap
- Model comparison
- Confusion matrix
- ROC curve
- Feature importance

Stored in:

```
plots/
```

---

# FastAPI Deployment

A REST API was created for model inference.

Application:

```
src/api.py
```

Run locally:

```bash
uvicorn src.api:app --reload
```

API documentation:

```
http://127.0.0.1:8000/docs
```

---

# Prediction Example

## Request

```json
{
  "age": 35,
  "tenure_months": 12,
  "monthly_charges": 90,
  "total_charges": 1500,
  "contract_type": "month-to-month",
  "internet_service": "Fiber",
  "payment_method": "Electronic Check",
  "support_calls": 5,
  "late_payments": 2
}
```

## Response

```json
{
  "prediction": "Yes",
  "probability": 0.695
}
```

---

# How to Run the Project

## 1. Create Environment

Create and activate Python environment:

```bash
conda create -n churn python=3.11

conda activate churn
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 2. Generate Dataset

Open Jupyter Notebook:

```bash
jupyter notebook
```

Run:

```
01.data_generation.ipynb
```

Generated files:

```
data/churn.csv

plots/
```

---

## 3. Data Processing

Run:

```
02.processing.ipynb
```

Generated files:

```
data/processed/

X_train.csv
X_test.csv
y_train.csv
y_test.csv
```

---

## 4. Model Training and MLflow Tracking

Run:

```
03.model_training_mlflow.ipynb
```

Generated files:

```
models/model.pkl

mlruns/

plots/
```

---

## 5. Run FastAPI Application

Start API:

```bash
uvicorn src.api:app --reload
```

Open:

```
http://127.0.0.1:8000/docs
```

for example use the example below as JSON

{
  "age": 35,
  "tenure_months": 12,
  "monthly_charges": 90,
  "total_charges": 1500,
  "contract_type": "month-to-month",
  "internet_service": "Fiber",
  "payment_method": "Electronic Check",
  "support_calls": 5,
  "late_payments": 2
}

### See examples at images folder 
---

# API Testing

The API endpoint was tested using Pytest.

Test file:

```
tests/test_api.py
```

Run:

```bash
pytest
```

Expected result:

```
1 passed
```

#### See examples at images folder 

---

# Docker Deployment

The API was containerized using Docker.

Build image:

```bash
docker build -t churn-api .
```

Run container:

```bash
docker run -p 8000:8000 churn-api
```

Access:

```
http://127.0.0.1:8000/docs
```

---

# Kubernetes Deployment

The application was deployed using Kubernetes with Docker Desktop Kubernetes.

Kubernetes manifests:

```
k8s/

deployment.yaml

service.yaml
```

Deploy:

```bash
kubectl apply -f k8s/
```

Check pods:

```bash
kubectl get pods
```

Check service:

```bash
kubectl get service
```

Access API through Kubernetes port forwarding:

http://127.0.0.1:8001/docs
or
```bash
kubectl port-forward deployment/churn-api 8001:8000)


#######################################################################

```markdown
# Validation Summary

The complete system was tested successfully:

| Component | Status |
|---|---|
| Data pipeline | ✅ Passed |
| Model training | ✅ Passed |
| MLflow tracking | ✅ Passed |
| FastAPI endpoint | ✅ Passed |
| Pytest API test | ✅ Passed |
| Docker deployment | ✅ Passed |
| Kubernetes deployment | ✅ Passed |
| Prediction request | ✅ Passed |

#######################################################################


# Project Workflow Summary

```
Data Generation

        ↓

Data Processing

        ↓

Model Training + MLflow

        ↓

FastAPI Deployment

        ↓

Docker Container

        ↓

Kubernetes Deployment

        ↓

Prediction API
```
#######################################################################
