# from uuid import UUID

# from sqlmodel import Field

# from app.db.models.base import BaseModel


# class Complaint(BaseModel, table=True):

#     __tablename__ = "complaints"

#     guest_id: UUID = Field(
#         foreign_key="guests.id"
#     )

#     room_number: str

#     issue: str

#     priority: str = "MEDIUM"

#     status: str = "OPEN"