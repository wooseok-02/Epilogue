import asyncio
from app.db.session import engine
from app.models.base import Base
from app.models import user, episode, title, persona

async def init_models():
    async with engine.begin() as conn:
        print("📌 Dropping all tables...")
        await conn.run_sync(Base.metadata.drop_all)  # 필요하면 삭제
        print("📌 Creating all tables...")
        await conn.run_sync(Base.metadata.create_all)
        print("✅ Tables created successfully!")

if __name__ == "__main__":
    asyncio.run(init_models())