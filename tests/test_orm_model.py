from ORM.session import main, create_all_tables
import pytest

@pytest.mark.asyncio
async def test_engine_work():
    res = await main()
    assert res == 1


@pytest.mark.asyncio
async def test_create_all_tables():
    await create_all_tables()
