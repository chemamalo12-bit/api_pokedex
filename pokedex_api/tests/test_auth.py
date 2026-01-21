def test_register_user(client):
    response = client.post(
        "/api/v1/auth/register",
        json={
            "username": "testuser",
            "email": "test@test.com",
            "password": "123456"
        },
    )
    assert response.status_code == 201
    assert "access_token" in response.json()


def test_login_user(client):
    response = client.post(
        "/api/v1/auth/login",
        data={
            "username": "testuser",
            "password": "123456"
        },
    )
    assert response.status_code == 200
    assert "access_token" in response.json()
