# from uuid import UUID
# from datetime import date

# from sqlmodel import Field

# from app.db.models.base import BaseModel


# class Booking(BaseModel, table=True):

#     __tablename__ = "bookings"

#     guest_id: UUID = Field(
#         foreign_key="guests.id"
#     )

#     room_id: UUID = Field(
#         foreign_key="rooms.id"
#     )

#     check_in: date

#     check_out: date

#     booking_status: str = "PENDING"