
import os
import tempfile

from fastapi import FastAPI, File, HTTPException, UploadFile
from pydantic import ValidationError

from app.extraction.parser import parse_insurance_card
from app.schemas.insurance import InsuranceCard
from app.insurance.mock_client import verify_eligibility

from app.ai.summary import generate_coverage_summary

app = FastAPI(
    title="Insurance Eligibility Verification API",
    description="Extract and verify insurance information.",
    version="1.0.0",
)


def process_insurance_card(image_path: str) -> dict:
    # 1. Extract information
    extracted_data = parse_insurance_card(image_path)

    # 2. Validate information
    validated_data = InsuranceCard(**extracted_data)

    # 3. Convert to dictionary
    insurance_data = validated_data.model_dump()

    # 4. Verify eligibility
    eligibility_response = verify_eligibility(insurance_data)

    # 5. Return results
    return {
    "insurance_information": insurance_data,
    "eligibility": eligibility_response,
    "coverage_summary": generate_coverage_summary(
        eligibility_response
    ),
}


@app.get("/")
def home():
    return {"message": "Insurance Verification API is running"}


@app.post("/verify")
async def verify_insurance(file: UploadFile = File(...)):
    contents = await file.read(10 * 1024 * 1024 + 1)

    if not contents:
        raise HTTPException(status_code=400, detail="Empty file.")

    if len(contents) > 10 * 1024 * 1024:
        raise HTTPException(status_code=413, detail="File exceeds 10 MB.")

    if not (file.content_type or "").startswith("image/"):
        raise HTTPException(status_code=400, detail="Please upload an image.")

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            suffix=".png", delete=False
        ) as temp_file:
            temp_file.write(contents)
            temp_path = temp_file.name

        return process_insurance_card(temp_path)

    except ValidationError as exc:
        raise HTTPException(status_code=422, detail=exc.errors())

    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
