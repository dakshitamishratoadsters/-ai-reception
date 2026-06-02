from uuid import UUID

from sqlmodel import Field

from app.db.models.base import BaseModel


class CallTranscript(BaseModel, table=True):

    __tablename__ = "call_transcripts"

    call_id: UUID = Field(
        foreign_key="calls.id"
    )

    speaker: str

    message: str