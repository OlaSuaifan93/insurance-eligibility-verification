
import re
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, field_validator


class InsuranceCard(BaseModel):
    subscriber_name: str
    member_id: str
    group_number: str
    payer: str
    plan: str
    effective_date: str

    @field_validator(
        "subscriber_name",
        "member_id",
        "group_number",
        "payer",
        "plan",
        "effective_date",
    )
    @classmethod
    def validate_not_empty(cls, value):
        if not value or not value.strip():
            raise ValueError("This field cannot be empty")
        return value.strip()

    @field_validator("effective_date")
    @classmethod
    def validate_date(cls, value):
        try:
            datetime.strptime(value, "%m/%d/%Y")
        except ValueError:
            raise ValueError("Date must be in MM/DD/YYYY format")
        return value
