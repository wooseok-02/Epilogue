#페르소나 생성,목록확인,수정,삭제 로직 구현

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import insert
from fastapi import HTTPException, status

from app.models.persona import persona
from app.models.user import User
from app.schemas.persona import PersonaCreate, PersonaResponse
from app.api.persona import current_user

async def create_persona(currnet_user: User, payload: PersonaCreate, db : AsyncSession):
    stmt = insert(persona).values(
        user_id = getattr(current_user, "user_id", getattr(currnet_user, "id", None)),
        name = payload.name,
        gender = payload.gender,
        age_range = payload.ageRange,
        mbti = payload.mbti,
        answers = payload.answers
    ).returning(persona.persona_id, persona.mbti, persona.name)

    result = await db.execute(stmt)
    persona_id, mbti, name = result.one()
    await db.commit()

    return {
        "personaId" : persona_id,
        "mbti" : mbti,
        "name" : name,
        "message" : (
            "새로운 페르소나 생성을 완료하였습니다.\n"
            "페르소나는 '수정이 불가능한 고정된 인격입니다."
            "변경이 필요한 경우 삭제 후 새로 생성하는 방식만 허용됩니다."
        )
    }
