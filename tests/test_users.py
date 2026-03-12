from services.user_service import UserService
from factories.user_factory import UserFactory
from models.user_model import User
from utils.performance import validate_response_time

def test_get_all_users():

    response = UserService.get_all_users()
    validate_response_time(response)
    assert response.status_code == 200
    
    users = response.json()

    print("Users:", users)

    assert len(users) > 0


def test_get_single_user():

    response = UserService.get_user(1)
    validate_response_time(response)
    assert response.status_code == 200

    user = User(**response.json())

    assert user.email is not None


def test_create_user():

    payload = UserFactory.create()

    response = UserService.create_user(payload)
    validate_response_time(response)
    print(response.json())

    assert response.status_code in [200, 201]