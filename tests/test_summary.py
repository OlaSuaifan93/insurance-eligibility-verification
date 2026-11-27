
from app.ai.summary import generate_coverage_summary


def test_generate_coverage_summary():
    eligibility = {
        "status": "active",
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
    }

    summary = generate_coverage_summary(eligibility)

    assert "active" in summary
    assert "Primary Care" in summary
    assert "$25.00" in summary
    assert "$1,500.00" in summary
    assert "simulated" in summary
