"""Service layer for contracts.

Encapsulates business logic and database interactions.
"""

from datetime import date
from typing import List

from sqlalchemy.ext.asyncio import AsyncSession

from models.contract import Contract
from models.material import Material
from schemas.contract import ContractCreate, ContractRead, MaterialCreate, MaterialRead


async def create_contract(session: AsyncSession, contract_in: ContractCreate) -> ContractRead:
    # Create contract instance
    contract = Contract(
        title=contract_in.title,
        description=contract_in.description,
        start_date=contract_in.start_date,
        end_date=contract_in.end_date,
        status=contract_in.status,
    )
    # Add materials
    for mat_in in contract_in.materials:
        material = Material(name=mat_in.name, quantity=mat_in.quantity, unit=mat_in.unit)
        contract.materials.append(material)
    session.add(contract)
    await session.commit()
    await session.refresh(contract)
    return ContractRead.from_orm(contract)


async def get_contract(session: AsyncSession, contract_id: int) -> ContractRead | None:
    result = await session.get(Contract, contract_id)
    if not result:
        return None
    return ContractRead.from_orm(result)


async def list_contracts(session: AsyncSession) -> List[ContractRead]:
    result = await session.execute("SELECT * FROM contracts")
    contracts = result.scalars().all()
    return [ContractRead.from_orm(c) for c in contracts]

__all__ = ["create_contract", "get_contract", "list_contracts"]
