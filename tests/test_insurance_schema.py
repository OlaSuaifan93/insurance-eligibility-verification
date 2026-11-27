
from app.extraction.parser import parse_insurance_card
from app.schemas.insurance import InsuranceCard


def test_insurance_card_extraction_and_validation():
    extracted_data = parse_insurance_card(
        "tests/sample_data/sample_insurance_card.png"
    )

    validated_data = InsuranceCard(**extracted_data)

    assert validated_data.subscriber_name == "Jane Doe"
    assert validated_data.member_id == "CH123456789"
    assert validated_data.group_number == "GRP001234"
    assert validated_data.payer == "ClearHealth Insurance"
    assert validated_data.plan == "HMO Silver"
    assert validated_data.effective_date == "01/01/2025"
