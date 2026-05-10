"""
Pydantic schemas for API payloads.
"""
from pydantic import BaseModel, Field
from datetime import date
from typing import List, Optional

class ContractBase(BaseModel):
    homeowner_name: str
    amount: float
    start_date: date
    end_date: date
    terms: Optional[str] = None

class ContractCreate(ContractBase):
    pass

class Contract(ContractBase):
    id: int

    class Config:
        orm_mode = True

class MaterialBase(BaseModel):
    name: str
    quantity_in_stock: float
    unit_price: float
    order_threshold: float = 10.0

class MaterialCreate(MaterialBase):
    pass

class Material(MaterialBase):
    id: int

    class Config:
        orm_mode = True

class MaterialOrderBase(BaseModel):
    material_id: int
    quantity_requested: float

class MaterialOrderCreate(MaterialOrderBase):
    pass

class MaterialOrder(MaterialOrderBase):
    id: int
    status: str

    class Config:
        orm_mode = True

# Similar schemas for Schedule, etc.
