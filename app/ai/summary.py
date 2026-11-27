
def generate_coverage_summary(eligibility: dict) -> str:
    status = eligibility["status"].lower()
    coverage = eligibility["coverage"]
    copays = eligibility["copay"]
    deductible = eligibility["deductible"]

    if status == "active":
        status_text = "The insurance coverage is currently marked as active."
    else:
        status_text = f"The insurance coverage status is {status}."

    covered_services = [
        service.replace("_", " ").title()
        for service, covered in coverage.items()
        if covered
    ]

    if covered_services:
        coverage_text = (
            "Covered services include: "
            + ", ".join(covered_services)
            + "."
        )
    else:
        coverage_text = "No covered services were identified."

    copay_text = (
        f"Copays are ${copays['primary_care']:.2f} "
        f"for primary care, "
        f"${copays['specialist']:.2f} for specialists, "
        f"and ${copays['emergency']:.2f} for emergency services."
    )

    deductible_text = (
        f"The individual deductible is "
        f"${deductible['individual']:,.2f}, "
        f"with ${deductible['remaining']:,.2f} remaining."
    )

    return " ".join([
        status_text,
        coverage_text,
        copay_text,
        deductible_text,
        "These results are simulated and have not been verified "
        "with an actual insurance payer."
    ])
