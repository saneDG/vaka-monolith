import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from datetime import date
import os
import tempfile

from src.main import app
from src.core.database import Base, get_db
from src.models.henkilo import Henkilo, HenkilostoRooli
from src.models.lapsi import Lapsi, Vanhempi
from src.core.security import get_password_hash, create_access_token

# Create test database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(scope="module")
def client():
    Base.metadata.create_all(bind=engine)
    with TestClient(app) as c:
        yield c
    Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="module")
def test_user_token(client):
    """Create a test user and return JWT token"""
    db = TestingSessionLocal()
    
    # Create test director
    test_user = Henkilo(
        nimi="Test Director",
        rooli=HenkilostoRooli.JOHTAJA,
        email="director@test.com",
        salasana_hash=get_password_hash("testpass123")
    )
    db.add(test_user)
    db.commit()
    db.refresh(test_user)
    
    # Create JWT token
    token = create_access_token(data={"sub": str(test_user.id)})
    db.close()
    
    return token

def test_create_lapsi_valid_data(client, test_user_token):
    """Test POST /api/lapset with valid data returns 201"""
    lapsi_data = {
        "etunimi": "Matti",
        "sukunimi": "Virtanen",
        "syntymaika": "2021-03-15",
        "ryhma": "Aurinko",
        "erityistarpeet": "Ei erityistarpeita",
        "allergiat": "Ei allergioita",
        "vanhemmat": [
            {
                "nimi": "Anna Virtanen",
                "puhelin": "+358401234567",
                "email": "anna.virtanen@example.com",
                "jarjestys": 1
            },
            {
                "nimi": "Pekka Virtanen", 
                "puhelin": "+358407654321",
                "email": "pekka.virtanen@example.com",
                "jarjestys": 2
            }
        ]
    }
    
    headers = {"Authorization": f"Bearer {test_user_token}"}
    response = client.post("/api/lapset/", json=lapsi_data, headers=headers)
    
    assert response.status_code == 201
    data = response.json()
    assert data["etunimi"] == "Matti"
    assert data["sukunimi"] == "Virtanen"
    assert data["ryhma"] == "Aurinko"
    assert len(data["vanhemmat"]) == 2

def test_create_lapsi_missing_fields(client, test_user_token):
    """Test POST /api/lapset with missing required fields returns 422"""
    lapsi_data = {
        "etunimi": "Matti",
        # Missing sukunimi, syntymaika, ryhma
        "vanhemmat": []
    }
    
    headers = {"Authorization": f"Bearer {test_user_token}"}
    response = client.post("/api/lapset/", json=lapsi_data, headers=headers)
    
    assert response.status_code == 422

def test_get_lapset_without_token(client):
    """Test GET /api/lapset without JWT token returns 401"""
    response = client.get("/api/lapset/")
    assert response.status_code == 401

def test_get_lapset_with_token(client, test_user_token):
    """Test GET /api/lapset with valid token returns 200"""
    headers = {"Authorization": f"Bearer {test_user_token}"}
    response = client.get("/api/lapset/", headers=headers)
    
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

def test_gdpr_delete_lapsi(client, test_user_token):
    """Test DELETE /api/lapset/{id}/gdpr removes all PII"""
    # First create a child
    lapsi_data = {
        "etunimi": "GDPR",
        "sukunimi": "Test",
        "syntymaika": "2020-01-01",
        "ryhma": "Test",
        "vanhemmat": [
            {
                "nimi": "Test Parent",
                "puhelin": "+358401111111",
                "email": "test@example.com",
                "jarjestys": 1
            }
        ]
    }
    
    headers = {"Authorization": f"Bearer {test_user_token}"}
    create_response = client.post("/api/lapset/", json=lapsi_data, headers=headers)
    assert create_response.status_code == 201
    
    lapsi_id = create_response.json()["id"]
    
    # Verify child exists
    get_response = client.get(f"/api/lapset/{lapsi_id}", headers=headers)
    assert get_response.status_code == 200
    
    # GDPR delete
    delete_response = client.delete(f"/api/lapset/{lapsi_id}/gdpr", headers=headers)
    assert delete_response.status_code == 200
    
    # Verify child is gone
    get_after_delete = client.get(f"/api/lapset/{lapsi_id}", headers=headers)
    assert get_after_delete.status_code == 404

def test_unauthorized_gdpr_delete(client):
    """Test GDPR delete without proper authorization fails"""
    # Try to delete without token
    response = client.delete("/api/lapset/1/gdpr")
    assert response.status_code == 401

def test_search_lapset(client, test_user_token):
    """Test search functionality"""
    headers = {"Authorization": f"Bearer {test_user_token}"}
    
    # Search for children
    response = client.get("/api/lapset/search/?q=Matti", headers=headers)
    assert response.status_code == 200
    
    data = response.json()
    assert isinstance(data, list)

def test_update_lapsi(client, test_user_token):
    """Test updating child information"""
    # First create a child
    lapsi_data = {
        "etunimi": "Update",
        "sukunimi": "Test",
        "syntymaika": "2020-01-01",
        "ryhma": "Test",
        "vanhemmat": [
            {
                "nimi": "Test Parent",
                "puhelin": "+358401111111",
                "email": "test@example.com",
                "jarjestys": 1
            }
        ]
    }
    
    headers = {"Authorization": f"Bearer {test_user_token}"}
    create_response = client.post("/api/lapset/", json=lapsi_data, headers=headers)
    assert create_response.status_code == 201
    
    lapsi_id = create_response.json()["id"]
    
    # Update the child
    update_data = {
        "ryhma": "Updated Group"
    }
    
    update_response = client.put(f"/api/lapset/{lapsi_id}", json=update_data, headers=headers)
    assert update_response.status_code == 200
    
    updated_data = update_response.json()
    assert updated_data["ryhma"] == "Updated Group"
    assert updated_data["etunimi"] == "Update"  # Should remain unchanged