import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from datetime import date, datetime

from src.main import app
from src.core.database import Base, get_db
from src.models.henkilo import Henkilo, HenkilostoRooli, HenkilostoRyhma
from src.models.lapsi import Lapsi, Vanhempi
from src.models.kirjautuminen import Kirjautuminen, KirjautuminenTyyppi
from src.core.security import get_password_hash, create_access_token

# Create test database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test_kirjautuminen.db"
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
def test_data(client):
    """Create test data: user, child, and return tokens"""
    db = TestingSessionLocal()
    
    # Create test teacher
    test_user = Henkilo(
        nimi="Test Teacher",
        rooli=HenkilostoRooli.OPETTAJA,
        email="teacher@test.com",
        salasana_hash=get_password_hash("testpass123")
    )
    db.add(test_user)
    db.flush()
    
    # Assign teacher to group
    group_assignment = HenkilostoRyhma(
        henkilosto_id=test_user.id,
        ryhma="TestGroup"
    )
    db.add(group_assignment)
    
    # Create test child
    test_child = Lapsi(
        etunimi="Test",
        sukunimi="Child",
        syntymaika=date(2020, 1, 1),
        ryhma="TestGroup"
    )
    db.add(test_child)
    db.flush()
    
    # Create parent
    test_parent = Vanhempi(
        lapsi_id=test_child.id,
        nimi="Test Parent",
        puhelin="+358401234567",
        email="parent@test.com",
        jarjestys=1
    )
    db.add(test_parent)
    
    db.commit()
    
    # Create JWT token
    token = create_access_token(data={"sub": str(test_user.id)})
    
    result = {
        "token": token,
        "user_id": test_user.id,
        "child_id": test_child.id
    }
    
    db.close()
    return result

def test_check_in_child(client, test_data):
    """Test checking in a child"""
    headers = {"Authorization": f"Bearer {test_data['token']}"}
    
    check_in_data = {
        "lapsi_id": test_data["child_id"],
        "tyyppi": "TULO",
        "huomiot": "Normal check-in"
    }
    
    response = client.post("/api/kirjautumiset/", json=check_in_data, headers=headers)
    assert response.status_code == 201
    
    data = response.json()
    assert data["lapsi_id"] == test_data["child_id"]
    assert data["tyyppi"] == "TULO"
    assert data["kirjaaja_id"] == test_data["user_id"]

def test_duplicate_check_in_prevention(client, test_data):
    """Test that duplicate check-ins are prevented"""
    headers = {"Authorization": f"Bearer {test_data['token']}"}
    
    check_in_data = {
        "lapsi_id": test_data["child_id"],
        "tyyppi": "TULO"
    }
    
    # First check-in should succeed
    response1 = client.post("/api/kirjautumiset/", json=check_in_data, headers=headers)
    assert response1.status_code == 201
    
    # Second check-in should fail with 409 Conflict
    response2 = client.post("/api/kirjautumiset/", json=check_in_data, headers=headers)
    assert response2.status_code == 409

def test_check_out_after_check_in(client, test_data):
    """Test full flow: check-in → verify present → check-out → verify absent"""
    headers = {"Authorization": f"Bearer {test_data['token']}"}
    
    # Check in
    check_in_data = {
        "lapsi_id": test_data["child_id"],
        "tyyppi": "TULO"
    }
    
    check_in_response = client.post("/api/kirjautumiset/", json=check_in_data, headers=headers)
    assert check_in_response.status_code == 201
    
    # Verify child is present
    present_response = client.get("/api/kirjautumiset/paikalla", headers=headers)
    assert present_response.status_code == 200
    
    present_children = present_response.json()
    child_ids = [child["lapsi_id"] for child in present_children]
    assert test_data["child_id"] in child_ids
    
    # Check out
    check_out_data = {
        "lapsi_id": test_data["child_id"],
        "tyyppi": "LAHTO"
    }
    
    check_out_response = client.post("/api/kirjautumiset/", json=check_out_data, headers=headers)
    assert check_out_response.status_code == 201
    
    # Verify child is no longer present
    present_after_checkout = client.get("/api/kirjautumiset/paikalla", headers=headers)
    assert present_after_checkout.status_code == 200
    
    present_children_after = present_after_checkout.json()
    child_ids_after = [child["lapsi_id"] for child in present_children_after]
    assert test_data["child_id"] not in child_ids_after

def test_get_attendance_by_date(client, test_data):
    """Test getting attendance records by date"""
    headers = {"Authorization": f"Bearer {test_data['token']}"}
    
    # Create some attendance records first
    check_in_data = {
        "lapsi_id": test_data["child_id"],
        "tyyppi": "TULO"
    }
    
    client.post("/api/kirjautumiset/", json=check_in_data, headers=headers)
    
    # Get today's attendance
    today = date.today().isoformat()
    response = client.get(f"/api/kirjautumiset/paiva/{today}", headers=headers)
    
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0

def test_get_child_attendance_history(client, test_data):
    """Test getting attendance history for specific child"""
    headers = {"Authorization": f"Bearer {test_data['token']}"}
    
    # Create some attendance records
    for tyyppi in ["TULO", "LAHTO"]:
        check_data = {
            "lapsi_id": test_data["child_id"],
            "tyyppi": tyyppi
        }
        client.post("/api/kirjautumiset/", json=check_data, headers=headers)
    
    # Get child's attendance history
    response = client.get(f"/api/kirjautumiset/lapsi/{test_data['child_id']}", headers=headers)
    
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 2  # Should have at least the records we created

def test_get_group_ratio_status(client, test_data):
    """Test getting group ratio status"""
    headers = {"Authorization": f"Bearer {test_data['token']}"}
    
    # Check in a child to have some data
    check_in_data = {
        "lapsi_id": test_data["child_id"],
        "tyyppi": "TULO"
    }
    client.post("/api/kirjautumiset/", json=check_in_data, headers=headers)
    
    # Get group ratio status
    response = client.get("/api/kirjautumiset/ratio/TestGroup", headers=headers)
    
    assert response.status_code == 200
    data = response.json()
    
    assert data["ryhma"] == "TestGroup"
    assert "lapsi_maara" in data
    assert "henkilosto_maara" in data
    assert "suhde" in data
    assert "raja_ylittynyt" in data
    assert "alle_3v_maara" in data
    assert "yli_3v_maara" in data

def test_get_all_groups_ratio_status(client, test_data):
    """Test getting ratio status for all groups"""
    headers = {"Authorization": f"Bearer {test_data['token']}"}
    
    response = client.get("/api/kirjautumiset/ratio", headers=headers)
    
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

def test_unauthorized_access(client):
    """Test that endpoints require authentication"""
    # Test without token
    response = client.get("/api/kirjautumiset/paikalla")
    assert response.status_code == 401
    
    # Test with invalid token
    headers = {"Authorization": "Bearer invalid_token"}
    response = client.get("/api/kirjautumiset/paikalla", headers=headers)
    assert response.status_code == 401

def test_check_in_nonexistent_child(client, test_data):
    """Test checking in a child that doesn't exist"""
    headers = {"Authorization": f"Bearer {test_data['token']}"}
    
    check_in_data = {
        "lapsi_id": 99999,  # Non-existent child
        "tyyppi": "TULO"
    }
    
    response = client.post("/api/kirjautumiset/", json=check_in_data, headers=headers)
    assert response.status_code == 409  # Should return conflict for non-existent child