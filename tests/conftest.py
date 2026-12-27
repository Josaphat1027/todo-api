import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database.dependance import get_db
from tests.fixtures.database import db_session
from app.modules.permissions_role.models.permission import Permission
from app.modules.permissions_role.models.role import Role
from app.modules.users.models.user import User
from app.core.token import create_access_token

@pytest.fixture
def client(db_session):
    def override_get_db():
        yield db_session
    app.dependency_overrides[get_db] = override_get_db
    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.pop(get_db, None)

@pytest.fixture
def require_role_client(client, db_session):
    def authenticated_client(*permissions):
        list_permissions = []
        for permission in permissions:
         list_permissions.append(Permission(name=permission, description = f"permission {permission}"))

        role = Role(
        name="test_user",
        description="Role for testing",
        permissions=list_permissions
        )

        user = User(
        name="Test User",
        email="test@example.com",
        hashed_password="test_hashed_password",
        role=role
        )

        db_session.add(user)
        db_session.flush()

        access_token = create_access_token(user.id)

        client.headers.update({
        "Authorization": f"Bearer {access_token}"
        })

        return client
    return authenticated_client