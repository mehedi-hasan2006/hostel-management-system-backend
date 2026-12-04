STUDENT_USER = {
    "name": "jessica",
    "roll": "101",
    "department": "CSE",
    "email": "student@test.com",
    "password": "student12345",
}

ROOM = {"room_number": "101", "capacity": 4, "rent_per_seat": "2500.00"}

STUDENT_INFO = {
    "name": "jessica",
    "phone": "01700000000",
    "roll": "201",
    "department": "EEE",
}


def test_register_student_success(client):
    response = client.post("/student/register", json=STUDENT_USER)
    assert response.status_code == 200
    assert response.json()["message"] == "User registered successfully"


def test_register_duplicate_email(client):
    client.post("/student/register", json=STUDENT_USER)
    response = client.post("/student/register", json=STUDENT_USER)
    assert response.status_code == 400


def test_login_success(client):
    client.post("/student/register", json=STUDENT_USER)
    response = client.post(
        "/admin/auth/login",
        data={"username": "student@test.com", "password": "student12345"},
    )
    assert response.status_code == 200
    assert "access_token" in response.json()


def test_login_wrong_password(client):
    client.post("/student/register", json=STUDENT_USER)
    response = client.post(
        "/admin/auth/login",
        data={"username": "student@test.com", "password": "wrong-password"},
    )
    assert response.status_code == 401


def test_login_unknown_email(client):
    response = client.post(
        "/admin/auth/login",
        data={"username": "nobody@test.com", "password": "whatever"},
    )
    assert response.status_code == 401



def test_admin_can_create_room(client, admin_headers):
    response = client.post("/rooms", json=ROOM, headers=admin_headers)
    assert response.status_code == 201
    assert response.json()["data"]["room_number"] == "101"


def test_duplicate_room_number(client, admin_headers):
    client.post("/rooms", json=ROOM, headers=admin_headers)
    response = client.post("/rooms", json=ROOM, headers=admin_headers)
    assert response.status_code == 400


def test_admin_can_list_rooms(client, admin_headers):
    client.post("/rooms", json=ROOM, headers=admin_headers)
    response = client.get("/rooms", headers=admin_headers)
    assert response.status_code == 200
    assert len(response.json()["data"]) == 1


def test_student_cannot_create_room(client, student_headers):
    response = client.post("/rooms", json=ROOM, headers=student_headers)
    assert response.status_code == 403


def test_create_room_without_token(client):
    response = client.post("/rooms", json=ROOM)
    assert response.status_code == 401


def test_admin_can_create_student(client, admin_headers):
    response = client.post("/students", json=STUDENT_INFO, headers=admin_headers)
    assert response.status_code == 201
    assert response.json()["message"] == "Student added successfully"


def test_student_cannot_create_student(client, student_headers):
    response = client.post("/students", json=STUDENT_INFO, headers=student_headers)
    assert response.status_code == 403


def test_create_student_without_token(client):
    response = client.post("/students", json=STUDENT_INFO)
    assert response.status_code == 401


def test_duplicate_roll_returns_400(client, admin_headers):
    client.post("/students", json=STUDENT_INFO, headers=admin_headers)
    response = client.post("/students", json=STUDENT_INFO, headers=admin_headers)
    assert response.status_code == 400