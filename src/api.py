from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd


app = FastAPI(
    title="Churn Prediction API"
)


# Load pipeline model

model = joblib.load(
    "models/model.pkl"
)



class Customer(BaseModel):

    age: int

    tenure_months: int

    monthly_charges: float

    total_charges: float

    contract_type: str

    internet_service: str

    payment_method: str

    support_calls: int

    late_payments: int



@app.get("/")
def home():

    return {
        "message": "Churn Prediction API is running"
    }



@app.post("/predict")
def predict(customer: Customer):

    data = pd.DataFrame(
        [customer.dict()]
    )


    probability = model.predict_proba(
        data
    )[0][1]


    prediction = model.predict(
        data
    )[0]


    result = "Yes" if prediction == 1 else "No"


    return {

        "prediction": result,

        "probability": round(
            float(probability),
            3
        )

    }