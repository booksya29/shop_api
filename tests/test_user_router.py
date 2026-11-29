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



class TestUserApi:
    @pytest.mark.usefixtures("drop_tables")
    @pytest.mark.usefixtures("connect_db_test")
    @pytest.mark.parametrize("get_request", [("GET", "http://127.0.0.1:8000/user", "{}")], indirect=True)
    @pytest.mark.asyncio
    async def test_user_list_show(self, get_request):
        print(get_request.json())
        app.state.conn.rollback()

    @pytest.mark.usefixtures('drop_tables')
    @pytest.mark.usefixtures('connect_db_test')
    @pytest.mark.asyncio
    @pytest.mark.parametrize("get_request, status_code", [(("POST", "http://127.0.0.1:8000/user", {"name": "booksya29","born_year": 2008,"budget": 0}), 201), 
                                                          (("POST", "http://127.0.0.1:8000/user", {"name": "booksya29","born_year": 2008,"budget": 0}), 409),], indirect=['get_request'])
    async def test_add_user(self, get_request, status_code):
        print(f"{get_request.json()}")
        assert get_request.status_code == status_code

