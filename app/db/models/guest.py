# from typing import Optional

# from sqlmodel import Field

# from app.db.models.base import BaseModel


# class Guest(BaseModel, table=True):

#     __tablename__ = "guests"

#     name: str

#     phone: str = Field(unique=True)

#     email: Optional[str] = None