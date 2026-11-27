
def verify_eligibility(insurance_data: dict) -> dict:
    """
    Simulate an insurance eligibility verification response.
    Uses synthetic data for development.
    """

    return {
        "status": "active",
        "payer": insurance_data["payer"],
        "member_id": insurance_data["member_id"],
        "plan": insurance_data["plan"],
        "coverage": {
            "medical": True,
            "primary_care": True,
            "specialist": True,
            "emergency": True,
        },
        "copay": {
            "primary_care": 25.00,
            "specialist": 50.00,
            "emergency": 150.00,
        },
        "deductible": {
            "individual": 1500.00,
            "remaining": 900.00,
        },
        "message": "Synthetic eligibility response for testing."
    }
