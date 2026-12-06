
from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from typing import Optional, Literal


# Allowed application statuses
ApplicationStatus = Literal[
    "Applied",
    "Interview",
    "Offer",
    "Rejected"
]


# Schema for creating an application
class ApplicationCreate(BaseModel):
    company: str = Field(min_length=1, max_length=100)
    role: str = Field(min_length=1, max_length=100)
    location: Optional[str] = Field(default=None, max_length=150)
    job_url: Optional[str] = Field(default=None, max_length=2048)
    status: ApplicationStatus = "Applied"
    notes: Optional[str] = Field(default=None, max_length=2000)

    @field_validator("company", "role")
    @classmethod
    def validate_required_text(cls, value):
        value = value.strip()

        if not value:
            raise ValueError("This field cannot be empty.")

        return value


# Schema for updating an application
class ApplicationUpdate(BaseModel):
    company: Optional[str] = Field(default=None, min_length=1, max_length=100)
    role: Optional[str] = Field(default=None, min_length=1, max_length=100)
    location: Optional[str] = Field(default=None, max_length=150)
    job_url: Optional[str] = Field(default=None, max_length=2048)
    status: Optional[ApplicationStatus] = None
    notes: Optional[str] = Field(default=None, max_length=2000)

    @field_validator("company", "role")
    @classmethod
    def validate_required_text(cls, value):
        if value is not None:
            value = value.strip()

            if not value:
                raise ValueError("This field cannot be empty.")

        return value


# Schema for displaying an application
class ApplicationResponse(BaseModel):
    id: int
    company: str
    role: str
    location: Optional[str]
    job_url: Optional[str]
    status: str
    applied_date: datetime
    notes: Optional[str]

    model_config = {"from_attributes": True}
