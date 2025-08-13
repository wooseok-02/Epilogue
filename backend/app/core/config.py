from pydantic_settings import BaseSettings   # 변경됨

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite+aiosqlite:///./epilogue.db"

    class Config:
        env_file = ".env"

settings = Settings()