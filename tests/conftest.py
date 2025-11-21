import asyncio
from collections.abc import AsyncGenerator

import pytest
from httpx import AsyncClient

from src.core.db import database, metadata, get_engine
from src.main import app


@pytest.fixture(scope="session")
def event_loop():
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(autouse=True, scope="session")
async def prepare_database() -> AsyncGenerator[None, None]:
    engine = get_engine()
    metadata.create_all(engine)
    await database.connect()
    yield
    await database.disconnect()
    metadata.drop_all(engine)


@pytest.fixture
async def async_client() -> AsyncGenerator[AsyncClient, None]:
    async with AsyncClient(app=app, base_url="http://testserver") as client:
        yield client


@pytest.fixture
async def access_token(async_client: AsyncClient) -> str:
    response = await async_client.post(
        "/auth/login",
        json={"username": "admin", "password": "admin"},
    )
    assert response.status_code == 200
    data = response.json()
    return data["access_token"]
