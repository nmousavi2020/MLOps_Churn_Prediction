from fastapi.testclient import TestClient

from src.api import app


client = TestClient(app)


def test_prediction_endpoint():

    payload = {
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


    response = client.post(
        "/predict",
        json=payload
    )


    assert response.status_code == 200


    result = response.json()


    assert "prediction" in result
    assert "probability" in result


    assert result["prediction"] in ["Yes", "No"]

    assert 0 <= result["probability"] <= 1