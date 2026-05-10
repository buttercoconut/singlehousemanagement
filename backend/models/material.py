"""Material ORM model.

Represents a material used in a contract.
"""

from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from . import Base

class Material(Base):
    __tablename__ = "materials"

    id = Column(Integer, primary_key=True, index=True)
    contract_id = Column(Integer, ForeignKey("contracts.id"), nullable=False)
    name = Column(String(200), nullable=False)
    quantity = Column(Integer, nullable=False, default=1)
    unit = Column(String(50), nullable=True)

    contract = relationship("Contract", back_populates="materials")

    def __repr__(self) -> str:
        return f"<Material {self.id} {self.name}>"

__all__ = ["Material"]
