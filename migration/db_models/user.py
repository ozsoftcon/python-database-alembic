from .base import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Boolean, Integer

class Users(Base):

    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        autoincrement=True,
        primary_key=True,
        index=True
    )
    first_name: Mapped[str] = mapped_column(String(50), nullable=False)
    last_name: Mapped[str] = mapped_column(String(50), nullable=False)
    age: Mapped[int] = mapped_column(Integer, nullable=True, default=None)