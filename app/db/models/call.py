from typing import Optional

from sqlmodel import Field
from sqlmodel import JSON

from app.db.models.base import BaseModel


class Call(BaseModel, table=True):

    __tablename__ = "calls"

    call_sid: Optional[str] = None

    caller_number: str

    intent: Optional[str] = None

    current_step: Optional[str] = None

    conversation_data: dict = Field(
        default_factory=dict,
        sa_type=JSON
    )

    call_status: str = "ACTIVE"

    started_at: Optional[str] = None

    ended_at: Optional[str] = None