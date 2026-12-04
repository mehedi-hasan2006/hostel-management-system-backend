import os

os.environ.setdefault("SECRET_KEY", "test-secret-key")

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from main import app
from database import get_db
from dependencies import bcrypt_context
from models import Base, User

test_engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSession = sessionmaker(bind=test_engine, autoflush=False, autocommit=False)

ADMIN_EMAIL = "admin@test.com"
ADMIN_PASSWORD = "admin12345"


def override_get_db():
    db = TestingSession()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(autouse=True)
def setup_database():
    Base.metadata.create_all(bind=test_engine)
    db = TestingSession()
    db.add(
        User(
            name="Admin",
            email=ADMIN_EMAIL,
            password=bcrypt_context.hash(ADMIN_PASSWORD),
            role="Admin",
        )
    )
    db.commit()
    db.close()
    yield
    Base.metadata.drop_all(bind=test_engine)


@pytest.fixture
def client():
    return TestClient(app)


def get_token(client, email, password):
    response = client.post(
        "/admin/auth/login",
        data={"username": email, "password": password},
    )
    return response.json()["access_token"]


@pytest.fixture
def admin_headers(client):
    token = get_token(client, ADMIN_EMAIL, ADMIN_PASSWORD)
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def student_headers(client):
    client.post(
        "/student/register",
        json={
            "name": "jessica",
            "roll": "101",
            "department": "CSE",
            "email": "student@test.com",
            "password": "student12345",
        },
    )
    token = get_token(client, "student@test.com", "student12345")
    return {"Authorization": f"Bearer {token}"}