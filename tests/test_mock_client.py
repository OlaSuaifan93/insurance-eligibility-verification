
from app.insurance.mock_client import verify_eligibility


def test_mock_eligibility_response():
    insurance_data = {
        "subscriber_name": "Jane Doe",
        "member_id": "CH123456789",
        "group_number": "GRP001234",
        "payer": "ClearHealth Insurance",
        "plan": "HMO Silver",
        "effective_date": "01/01/2025",
    }

    response = verify_eligibility(insurance_data)

    assert response["status"] == "active"
    assert response["payer"] == "ClearHealth Insurance"
    assert response["member_id"] == "CH123456789"
    assert response["coverage"]["medical"] is True
    assert response["copay"]["primary_care"] == 25.00
    assert response["deductible"]["individual"] == 1500.00
