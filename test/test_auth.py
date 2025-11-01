import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_register_user(client: AsyncClient):
    user_data = {
        "email": "chef@example.com",
        "password": "securepass123",
        "full_name": "Master Chef"
    }
    response = await client.post("/auth/register", json=user_data)
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == user_data["email"]
    assert data["full_name"] == user_data["full_name"]
    assert "id" in data
    assert "hashed_password" not in data


@pytest.mark.asyncio
async def test_register_duplicate_email(client: AsyncClient):
    user_data = {
        "email": "duplicate@example.com",
        "password": "pass123",
        "full_name": "User One"
    }
    await client.post("/auth/register", json=user_data)
    response = await client.post("/auth/register", json=user_data)
    assert response.status_code == 400
    assert "already registered" in response.json()["detail"].lower()


@pytest.mark.asyncio
async def test_login_success(client: AsyncClient):
    user_data = {
        "email": "login@example.com",
        "password": "testpass123",
        "full_name": "Login User"
    }
    await client.post("/auth/register", json=user_data)
    response = await client.post("/auth/login", json={"email": user_data["email"], "password": user_data["password"]})
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


@pytest.mark.asyncio
async def test_login_invalid_credentials(client: AsyncClient):
    response = await client.post("/auth/login", json={"email": "nonexistent@example.com", "password": "wrongpass"})
    assert response.status_code == 401

