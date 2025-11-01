import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_create_recipe(client: AsyncClient, auth_headers: dict):
    recipe_data = {
        "title": "Pasta Carbonara",
        "description": "Classic Italian pasta dish",
        "category": "Italian",
        "ingredient_ids": []
    }
    response = await client.post("/recipes/", json=recipe_data, headers=auth_headers)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == recipe_data["title"]
    assert data["description"] == recipe_data["description"]
    assert data["category"] == recipe_data["category"]
    assert "id" in data
    assert "owner_id" in data
    assert "ingredients" in data
    assert isinstance(data["ingredients"], list)


@pytest.mark.asyncio
async def test_create_recipe_unauthorized(client: AsyncClient):
    recipe_data = {
        "title": "Test Recipe",
        "description": "Test",
        "ingredient_ids": []
    }
    response = await client.post("/recipes/", json=recipe_data)
    assert response.status_code == 403  # HTTPBearer returns 403 instead of 401


@pytest.mark.asyncio
async def test_list_recipes(client: AsyncClient):
    response = await client.get("/recipes/")
    assert response.status_code == 200
    data = response.json()
    assert "items" in data
    assert "total" in data
    assert isinstance(data["items"], list)


@pytest.mark.asyncio
async def test_get_recipe(client: AsyncClient, auth_headers: dict):
    recipe_data = {
        "title": "Get Test Recipe",
        "description": "Test description",
        "ingredient_ids": []
    }
    create_response = await client.post("/recipes/", json=recipe_data, headers=auth_headers)
    recipe_id = create_response.json()["id"]
    
    response = await client.get(f"/recipes/{recipe_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == recipe_data["title"]
    assert "ingredients" in data
    assert isinstance(data["ingredients"], list)


@pytest.mark.asyncio
async def test_update_recipe(client: AsyncClient, auth_headers: dict):
    recipe_data = {
        "title": "Original Title",
        "description": "Original description",
        "ingredient_ids": []
    }
    create_response = await client.post("/recipes/", json=recipe_data, headers=auth_headers)
    recipe_id = create_response.json()["id"]
    
    update_data = {
        "title": "Updated Title",
        "description": "Updated description"
    }
    response = await client.put(f"/recipes/{recipe_id}", json=update_data, headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == update_data["title"]
    assert data["description"] == update_data["description"]


@pytest.mark.asyncio
async def test_delete_recipe(client: AsyncClient, auth_headers: dict):
    recipe_data = {
        "title": "Recipe to Delete",
        "description": "Will be deleted",
        "ingredient_ids": []
    }
    create_response = await client.post("/recipes/", json=recipe_data, headers=auth_headers)
    recipe_id = create_response.json()["id"]
    
    response = await client.delete(f"/recipes/{recipe_id}", headers=auth_headers)
    assert response.status_code == 204
    
    get_response = await client.get(f"/recipes/{recipe_id}")
    assert get_response.status_code == 404

