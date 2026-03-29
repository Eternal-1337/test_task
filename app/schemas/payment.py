from uuid import UUID
from datetime import datetime
from app.models.payment import Currency, PaymentStatus
from typing import Any
from pydantic import BaseModel, Field, HttpUrl, ConfigDict
from decimal import Decimal

class PaymentCreate(BaseModel):
    amount: Decimal = Field(gt=0)
    currency: Currency
    description: str = Field(max_length=255)
    metadata_json: dict[str, Any] | None = Field(
        default=None,
        validation_alias="metadata",
        serialization_alias="metadata_json"
    )
    webhook_url:HttpUrl

class PaymentResponse(BaseModel):
    id: UUID
    status:PaymentStatus
    created_at:datetime

    model_config = ConfigDict(from_attributes=True)

class PaymentDetail(PaymentResponse):
    amount:Decimal
    currency: Currency
    description:str
    metadata_json: dict[str, Any] | None = None
    processed_at: datetime | None = None