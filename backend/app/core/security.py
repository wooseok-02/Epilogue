from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.user import User
from app.db.session import get_db
from app.core.config import settings
from sqlalchemy import select



# 로그인할때 토큰을 헤더에서 꺼낼 준비 (Bearer)
oauth2_schme = OAuth2PasswordBearer(tokenUrl="/auth/login")
#디코드&DB에서 유저 조회
async def get_current_user(
    token : str = Depends(oauth2_schme),
    db : AsyncSession = Depends(get_db())       
):
    # 토큰이 없거나 깨졌을 때 실행
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="토큰이 유효하지 않아요.",
        headers={"WWWW.Authenticate": "Bearer"},
    )

    try:
        # 토큰 디코드 (유효기간 + 서명 확인) - 뭔 소린지 모름
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM]
        )
        user_id: int = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    
    # DB에서 유저 찾기
    result = await db.execute(
        select(User).where(User.user_id == user_id)
    )
    user = result.scalars().first()
    if user is None:
        raise credentials_exception

    return user
    