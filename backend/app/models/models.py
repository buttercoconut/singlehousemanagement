"""
SQLAlchemy models for core entities.
"""
from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class Contract(Base):
    __tablename__ = "contracts"
    id = Column(Integer, primary_key=True, index=True)
    homeowner_name = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    terms = Column(String, nullable=True)
    # relationships
    materials = relationship("Material", back_populates="contract")
    schedules = relationship("Schedule", back_populates="contract")

class Schedule(Base):
    __tablename__ = "schedules"
    id = Column(Integer, primary_key=True, index=True)
    contract_id = Column(Integer, ForeignKey("contracts.id"))
    phase = Column(String, nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    progress = Column(Float, default=0.0)
    contract = relationship("Contract", back_populates="schedules")

class Material(Base):
    __tablename__ = "materials"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    quantity_in_stock = Column(Float, default=0.0)
    unit_price = Column(Float, nullable=False)
    # For ordering
    order_threshold = Column(Float, default=10.0)

class MaterialOrder(Base):
    __tablename__ = "material_orders"
    id = Column(Integer, primary_key=True, index=True)
    material_id = Column(Integer, ForeignKey("materials.id"))
    quantity_requested = Column(Float, nullable=False)
    status = Column(String, default="pending")
    material = relationship("Material")

# Additional models can be added similarly (Labor, Cost, Customer, Document)
