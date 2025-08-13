from pydantic import BaseModel, EmailStr, root_validator, Field
from typing import Optional

# ✅ 1. 회원가입 요청 스키마
class UserCreate(BaseModel):
    email: EmailStr
    password: str
    passwordConfirm: str
    nickname: str
    age: int
    name: str
    mbti: str

    @root_validator
    def check_password_confirm(cls, values):
        pw = values.get("password")
        pw_confirm = values.get("passwordConfirm")
        if pw != pw_confirm :
            raise ValueError("비밀번호가 일치하지 않습니다")
        return values

# ✅ 2. 로그인 요청 스키마
class UserLogin(BaseModel):
    email: EmailStr
    password: str

# ✅ 3. 유저 응답 스키마
class UserResponse(BaseModel):
    userId: int = Field(...,alias=("user_id"))
    nickname: str
    email: EmailStr

    class Config:
        orm_mode = True  # ✅ ORM 객체 → Pydantic 변환 허용
        allow_population_by_field_name=True


