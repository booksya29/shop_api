from ORM.session import main
import pytest

@pytest.mark.asyncio
async def test_engine_work():
    res = await main()
    print(res)