import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_create_ingredient(client: AsyncClient, auth_headers: dict):
    ingredient_data = {"name": "Tomato"}
    response = await client.post("/ingredients/", json=ingredient_data, headers=auth_headers)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == ingredient_data["name"]
    assert "id" in data


@pytest.mark.asyncio
async def test_create_ingredient_unauthorized(client: AsyncClient):
    ingredient_data = {"name": "Unauthorized Ingredient"}
    response = await client.post("/ingredients/", json=ingredient_data)
    assert response.status_code == 403  # HTTPBearer returns 403 instead of 401


@pytest.mark.asyncio
async def test_list_ingredients(client: AsyncClient):
    response = await client.get("/ingredients/")
    assert response.status_code == 200
    data = response.json()
    assert "items" in data
    assert "total" in data
    assert isinstance(data["items"], list)


@pytest.mark.asyncio
async def test_get_ingredient(client: AsyncClient, auth_headers: dict):
    ingredient_data = {"name": "Get Test Ingredient"}
    create_response = await client.post("/ingredients/", json=ingredient_data, headers=auth_headers)
    ingredient_id = create_response.json()["id"]
    
    response = await client.get(f"/ingredients/{ingredient_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == ingredient_data["name"]


@pytest.mark.asyncio
async def test_update_ingredient(client: AsyncClient, auth_headers: dict):
    ingredient_data = {"name": "Original Name"}
    create_response = await client.post("/ingredients/", json=ingredient_data, headers=auth_headers)
    ingredient_id = create_response.json()["id"]
    
    update_data = {"name": "Updated Name"}
    response = await client.put(f"/ingredients/{ingredient_id}", json=update_data, headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == update_data["name"]


@pytest.mark.asyncio
async def test_delete_ingredient(client: AsyncClient, auth_headers: dict):
    ingredient_data = {"name": "Ingredient to Delete"}
    create_response = await client.post("/ingredients/", json=ingredient_data, headers=auth_headers)
    ingredient_id = create_response.json()["id"]
    
    response = await client.delete(f"/ingredients/{ingredient_id}", headers=auth_headers)
    assert response.status_code == 204
    
    get_response = await client.get(f"/ingredients/{ingredient_id}")
    assert get_response.status_code == 404

