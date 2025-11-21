import pytest

from httpx import AsyncClient


@pytest.mark.asyncio
async def test_crud_item_flow(async_client: AsyncClient, access_token: str):
    headers = {"Authorization": f"Bearer {access_token}"}

    # Create
    response = await async_client.post(
        "/items/",
        json={"title": "Item de teste", "description": "Descrição"},
        headers=headers,
    )
    assert response.status_code == 201
    item = response.json()
    item_id = item["id"]

    # List
    response = await async_client.get("/items/", headers=headers)
    assert response.status_code == 200
    items = response.json()
    assert any(i["id"] == item_id for i in items)

    # Get by id
    response = await async_client.get(f"/items/{item_id}", headers=headers)
    assert response.status_code == 200

    # Update
    response = await async_client.put(
        f"/items/{item_id}",
        json={"title": "Item atualizado", "description": "Nova descrição"},
        headers=headers,
    )
    assert response.status_code == 200
    updated = response.json()
    assert updated["title"] == "Item atualizado"

    # Delete
    response = await async_client.delete(f"/items/{item_id}", headers=headers)
    assert response.status_code == 204

    # Confirm deletion
    response = await async_client.get(f"/items/{item_id}", headers=headers)
    assert response.status_code == 404
