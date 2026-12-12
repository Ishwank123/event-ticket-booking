VALID = {"name": "Asha", "email": "asha@example.com", "password": "secret123"}


def register(client, **overrides):
    return client.post("/api/auth/register", json={**VALID, **overrides})


class TestRegister:
    def test_creates_user_and_returns_201(self, client):
        response = register(client)
        assert response.status_code == 201
        body = response.json()
        assert body["email"] == "asha@example.com"
        assert body["role"] == "user"

    def test_never_returns_password_or_hash(self, client):
        body = register(client).json()
        assert "password" not in body
        assert "password_hash" not in body

    def test_duplicate_email_is_rejected_case_insensitively(self, client):
        register(client)
        response = register(client, email="ASHA@example.com")
        assert response.status_code == 409

    def test_short_password_is_rejected(self, client):
        assert register(client, password="short").status_code == 422

    def test_invalid_email_is_rejected(self, client):
        assert register(client, email="not-an-email").status_code == 422

    def test_cannot_self_register_as_admin(self, client):
        response = register(client, role="admin")
        assert response.json()["role"] == "user"


class TestLogin:
    def test_returns_bearer_token_for_valid_credentials(self, client):
        register(client)
        response = client.post(
            "/api/auth/login", json={"email": "asha@example.com", "password": "secret123"}
        )
        assert response.status_code == 200
        assert response.json()["token_type"] == "bearer"
        assert response.json()["access_token"]

    def test_wrong_password_returns_401(self, client):
        register(client)
        response = client.post(
            "/api/auth/login", json={"email": "asha@example.com", "password": "wrong-pass"}
        )
        assert response.status_code == 401

    def test_unknown_email_returns_401(self, client):
        response = client.post(
            "/api/auth/login", json={"email": "nobody@example.com", "password": "secret123"}
        )
        assert response.status_code == 401
