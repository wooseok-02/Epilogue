from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.user import UserCreate, UserResponse, UserLogin
from app.services.user import create_user, login_user, logout_user 
from fastapi.security import OAuth2PasswordBearer

from app.models.user import User
from app.core.security import get_current_user

router = APIRouter(prefix="/api", tags=["user"])
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")  

# 회원가입 (POST /api/auth/signup)
@router.post("/auth/signup")
async def signup(payload: UserCreate, db: AsyncSession = Depends(get_db)):
    result = await create_user(payload,db)
    return result

@router.post("/auth/login")
async def login(payload: UserLogin, db: AsyncSession = Depends(get_db)):
    return await login_user(payload, get_db)

@router.post("/auth/logout")
async def logout(token: str = Depends(oauth2_scheme)):
    return await logout_user()

@router.get("/user/me")
async def read_user_me(current_user: User = Depends(get_current_user)):
    return current_user