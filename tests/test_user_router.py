
import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from main import app
from database import connect_db



@pytest.fixture(scope = "module")
def drop_tables():
    app.state.conn.cursor().execute("DELETE FROM users")
    app.state.conn.commit()

@pytest.fixture(scope="session")
def connect_db_test():
    conn = connect_db()
    app.state.conn = conn
    yield conn
    conn.close()


@pytest_asyncio.fixture
async def get_request(request):
    method, url, body = request.param
    async with AsyncClient(transport=ASGITransport(app=app)) as session:
        response = await session.request(method=method, url=url, json=body)
    return response


@pytest_asyncio.fixture(scope="function")
async def create_user():
    async with AsyncClient(transport=ASGITransport(app=app)) as session:
        response = await session.post(url = 'http://127.0.0.1:8000/user', json = {
  "name": "test_user",
  "born_year": 0,
  "budget": 0
})
        data:dict = response.json()
        print(data)
        id = data.get("id")
        print(id)
        yield data
        await session.delete(url=f"http://127.0.0.1:8000/user/{id}")
        

class TestUserApi:
    @pytest.mark.usefixtures("drop_tables")
    @pytest.mark.usefixtures("create_user")
    @pytest.mark.usefixtures("connect_db_test")
    @pytest.mark.parametrize("get_request", [("GET", "http://127.0.0.1:8000/user", "{}")], indirect=True)
    @pytest.mark.asyncio
    async def test_user_list_show(self, get_request):
        print(get_request.json())
        app.state.conn.rollback()
