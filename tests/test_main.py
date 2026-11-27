
from app.main import process_insurance_card


def test_complete_insurance_workflow():
    result = process_insurance_card(
        "tests/sample_data/sample_insurance_card.png"
    )

    # Check extracted insurance information
    insurance = result["insurance_information"]

    assert insurance["subscriber_name"] == "Jane Doe"
    assert insurance["member_id"] == "CH123456789"
    assert insurance["payer"] == "ClearHealth Insurance"

    # Check eligibility response
    eligibility = result["eligibility"]

    assert eligibility["status"] == "active"
    assert eligibility["coverage"]["medical"] is True

    print("\nComplete workflow result:")
    print(result)
