from pydantic import BaseModel, validator, Field
from typing import Dict

# ✅ 1. Persona 생성 요청 스키마
class PersonaCreate(BaseModel):
    name: str
    gender: str        # API는 문자열("girl"/"boy")을 받음
    ageRange: str = Field(..., alias="age_Range")
    answers: Dict[str, str]

    # ✅ gender 문자열 → Boolean 변환
    @validator("gender")
    def gender_to_bool(cls, v):
        v_lower = v.lower()
        if v_lower in ["girl", "female", "woman"]:
            return True   # DB에서 True = 여성
        elif v_lower in ["boy", "male", "man"]:
            return False  # DB에서 False = 남성
        raise ValueError("gender는 girl/boy 형식이어야 합니다.")


class PersonaResponse(BaseModel):
    PersonaId: int = Field(..., alias="persona_id")
    mbti: str
    name: str
    age_range: str = Field(...,alias="ageRange")
    message: str
    gender: str

    class Config:
        orm_mode = Trueallow_population_by_field_name = True # snake_case -> camel_case 변환
        schema_extra = {
            "exmple": {
                "personaId" : 101,
                "mbti" : "INFJ",
                "name" : "민시",
                "ageRange" : "20대 중반",
                "gender": "girl",
                "message" : "페릇소나 생성을 완료하였습니다."
            }
        }

