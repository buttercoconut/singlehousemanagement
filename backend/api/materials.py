"""API router for materials.

Provides endpoints for adding materials to a contract and listing them.
"""

from fastapi import APIRouter, Depends, HTTPException, status

from sqlalchemy.ext.asyncio import AsyncSession

from services.database import get_session
from services.material_service import create_material, list_materials
from schemas.contract import MaterialCreate, MaterialRead

router = APIRouter()


@router.post("/{contract_id}/", response_model=MaterialRead, status_code=status.HTTP_201_CREATED)
async def add_material_endpoint(
    contract_id: int,
    material_in: MaterialCreate,
    session: AsyncSession = Depends(get_session),
):
    return await create_material(session, contract_id, material_in)


@router.get("/{contract_id}/", response_model=list[MaterialRead])
async def list_materials_endpoint(
    contract_id: int,
    session: AsyncSession = Depends(get_session),
):
    return await list_materials(session, contract_id)
