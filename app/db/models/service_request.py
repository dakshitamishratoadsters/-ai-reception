# from uuid import UUID

# from sqlmodel import Field

# from app.db.models.base import BaseModel


# class ServiceRequest(BaseModel, table=True):

#     __tablename__ = "service_requests"

#     guest_id: UUID = Field(
#         foreign_key="guests.id"
#     )

#     room_number: str

#     service_type: str

#     status: str = "REQUESTED"