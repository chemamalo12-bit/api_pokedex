def test_get_teams_unauthorized(client):
    response = client.get("/api/v1/teams")
    assert response.status_code == 401
