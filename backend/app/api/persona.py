from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.models.user import User
from app.core.security import get_current_user
from app.schemas.persona import PersonaCreate
from app.services.persona import create_persona

router = APIRouter(prefix="/api", tags=["persona"])

@router.post("/persona/create")
async def create_persona_endpoint(
    payload: PersonaCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """
    - payload: 바디를 스키마로 검증한 결과
    - current_user: 토큰에서 뽑은 내 계정
    - db: 비동기 세션
    """
    return await create_persona(current_user, payload, db)