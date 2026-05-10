"""Contract ORM model.

Represents a construction contract for a single house.
"""

from datetime import date
from typing import Optional

from sqlalchemy import Column, Date, Integer, String, Text
from sqlalchemy.orm import relationship

from . import Base

class Contract(Base):
    __tablename__ = "contracts"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=True)
    status = Column(String(50), nullable=False, default="planned")

    # One‑to‑many relationship with materials
    materials = relationship("Material", back_populates="contract", cascade="all, delete-orphan")

    def __repr__(self) -> str:
        return f"<Contract {self.id} {self.title}>"

__all__ = ["Contract"]
