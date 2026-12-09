from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import text
from dotenv import load_dotenv
from os import getenv
from pathlib import Path
BASE_PATH = Path(__file__).parent.parent.absolute()


load_dotenv(BASE_PATH / ".env")
url = getenv("DB_URL")

engine = create_async_engine(url)

session = async_sessionmaker(engine, expire_on_commit=False)


class Base(DeclarativeBase):
    pass


async def main():
    async with session() as sess:
        res = await sess.execute(text("SELECT 1"))
        result = res.scalar_one_or_none()
        return result

from ORM.models import *
async def create_all_tables():
    async with engine.connect() as sess:
        await sess.run_sync(Base.metadata.drop_all)
        await sess.run_sync(Base.metadata.create_all)
        await sess.commit()