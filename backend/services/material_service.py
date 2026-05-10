"""Service layer for materials.

Handles CRUD operations for materials.
"""

from typing import List

from sqlalchemy.ext.asyncio import AsyncSession

from models.material import Material
from schemas.contract import MaterialCreate, MaterialRead


async def create_material(session: AsyncSession, contract_id: int, material_in: MaterialCreate) -> MaterialRead:
    material = Material(
        contract_id=contract_id,
        name=material_in.name,
        quantity=material_in.quantity,
        unit=material_in.unit,
    )
    session.add(material)
    await session.commit()
    await session.refresh(material)
    return MaterialRead.from_orm(material)


async def list_materials(session: AsyncSession, contract_id: int) -> List[MaterialRead]:
    result = await session.execute("SELECT * FROM materials WHERE contract_id = :cid", {"cid": contract_id})
    materials = result.scalars().all()
    return [MaterialRead.from_orm(m) for m in materials]

__all__ = ["create_material", "list_materials"]
