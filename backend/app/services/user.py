from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.user import User
from app.schemas.user import UserCreate
from fastapi import HTTPException
import bcrypt


async def create_user(user_data: UserCreate, db: AsyncSession):
    # 1. 이메일 중복 검사
    result = await db.excute(select(User).where(User.email == user_data.email))
    existing_user = result.scalar_one_none()
    if existing_user:
        raise HTTPException(status_code=400, detail="이미 가입된 이메일입니다.")
    
    # 2. 비밀번호 해시 처리
    hashed_pw = bcrypt.hashpw(user_data.password.encode('utf-8'),bcrypt.gensalt()).decode('utf-8')

    # 3. User 모델 생성
    new_user = User(
        email=user_data.email,
        password=hashed_pw,
        nickname=user_data.nickname,
        age=user_data.age,
        name=user_data.name,
        mbti=user_data.mbti
    )

    # 4. DB 저장
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)

    # 5. 응답 반환
    return {"message" : "회원가입을 완료하였습니다."}


# core/security.py 에 들어갈 내용
from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError
from passlib.context import CryptContext

# .env에 넣어두면 좋아요
SECRET_KEY = "CHANGE_ME_SUPER_SECRET"        # os.getenv로 바꿔도 됨
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)

def create_access_token(data: dict, expires_minutes: int = ACCESS_TOKEN_EXPIRE_MINUTES) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=expires_minutes)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException, status
from app.models.user import User
from app.schemas.user import UserLogin


# 로그인
async def login_user(payload: UserLogin, db: AsyncSession):
    # 1) 이메일로 유저 찾기
    result = await db.execute(select(User).where(User.email == payload.email))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="이메일 또는 비밀번호가 올바르지 않습니다.")

    # 2) 비밀번호 검증
    if not verify_password(payload.password, user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="이메일 또는 비밀번호가 올바르지 않습니다.")

    # 3) 토큰 생성 (sub=식별자)
    user_id = getattr(User, "user_id", getattr(user, "id", None))
    token = create_access_token({"sub": str(user_id)})

    # 4) 명세에 맞게 응답
    return {
        "accessToken": token,
        "userId": user_id,
        "nickname": user.nickname
    }

# 로그아웃 (JWT는 stateless라 서버에서 할 건 거의 없음)
async def logout_user():
    # 블랙리스트를 도입하지 않는 한, 클라이언트가 토큰을 폐기하면 끝.
    return {"message": "로그아웃되었습니다"}

