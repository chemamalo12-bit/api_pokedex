def test_list_pokedex(client):
    response = client.get("/api/v1/pokedex")
    assert response.status_code == 200

def test_get_pokedex_unauthorized(client):
    response = client.get("/api/v1/pokedex")
    assert response.status_code == 401
