"""
Business logic for contracts.
"""
from sqlalchemy.orm import Session
from ..models.models import Contract, Material, MaterialOrder
from ..schemas.schemas import ContractCreate, Contract
from ..database.database import get_db

class ContractService:
    def __init__(self, db: Session):
        self.db = db

    def create_contract(self, contract_in: ContractCreate) -> Contract:
        contract = Contract(**contract_in.dict())
        self.db.add(contract)
        self.db.commit()
        self.db.refresh(contract)
        return contract

    def get_contract(self, contract_id: int) -> Optional[Contract]:
        return self.db.query(Contract).filter(Contract.id == contract_id).first()

# Additional methods for update, delete, list
