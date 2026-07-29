"""Validated API models for calculation requests and responses."""

from datetime import date, datetime
from typing import Literal

from pydantic import BaseModel, Field


class BirthData(BaseModel):
    local_datetime: datetime
    timezone: str = Field(description="IANA timezone identifier used by the caller")
    utc_offset_minutes: int = Field(ge=-840, le=840)
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)
    time_accuracy: Literal["exact", "approximate", "unknown"] = "exact"


class NumerologyRequest(BaseModel):
    full_birth_name: str = Field(min_length=1, max_length=300)
    birth_date: date
    target_year: int = Field(ge=1, le=9999)


class AstrologyRequest(BaseModel):
    birth: BirthData
    house_system: Literal["placidus", "whole_sign", "equal"] = "placidus"


class CalculationEnvelope(BaseModel):
    schema_version: Literal["1.0"] = "1.0"
    profile: str
    engine_version: str
    result: dict
    warnings: list[str] = Field(default_factory=list)
