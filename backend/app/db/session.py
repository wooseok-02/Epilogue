from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import settings  # 나중에 환경변수에서 DB URL 불러올 예정

# DB URL (임시 하드코딩 가능)
DATABASE_URL = settings.DATABASE_URL if hasattr(settings, "DATABASE_URL") else "sqlite+aiosqlite:///./epilogue.db"

# 비동기 엔진 생성
engine = create_async_engine(DATABASE_URL, echo=True)

# 세션 팩토리 (세션을 만들어주는 역할)
AsyncSessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)

# FastAPI 의존성 주입용 함수
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session