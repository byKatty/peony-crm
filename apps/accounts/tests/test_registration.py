import pytest
from django.urls import reverse

from apps.accounts.models import User
from apps.organizations.models import Organization

VALID_PASSWORD = "S3curePass!123"


@pytest.mark.django_db
def test_register_without_invite_code_creates_organization_and_owner(client):
    response = client.post(
        reverse("register"),
        {
            "username": "newowner",
            "email": "",
            "password1": VALID_PASSWORD,
            "password2": VALID_PASSWORD,
            "organization_name": "Моя студия",
            "invite_code": "",
        },
    )

    assert response.status_code == 302
    user = User.objects.get(username="newowner")
    assert user.role == User.Role.OWNER
    assert user.organization is not None
    assert user.organization.name == "Моя студия"
    assert user.organization.owner_id == user.id


@pytest.mark.django_db
def test_register_with_valid_invite_code_joins_existing_org_as_employee(client):
    owner = User.objects.create_user(username="owner1", password=VALID_PASSWORD, role=User.Role.OWNER)
    org = Organization.objects.create(name="Existing Org", owner=owner)
    owner.organization = org
    owner.save()

    response = client.post(
        reverse("register"),
        {
            "username": "newemployee",
            "email": "",
            "password1": VALID_PASSWORD,
            "password2": VALID_PASSWORD,
            "organization_name": "",
            "invite_code": org.invite_code,
        },
    )

    assert response.status_code == 302
    user = User.objects.get(username="newemployee")
    assert user.role == User.Role.EMPLOYEE
    assert user.organization_id == org.id
    assert Organization.objects.count() == 1


@pytest.mark.django_db
def test_register_with_invalid_invite_code_creates_nothing(client):
    response = client.post(
        reverse("register"),
        {
            "username": "ghost",
            "email": "",
            "password1": VALID_PASSWORD,
            "password2": VALID_PASSWORD,
            "organization_name": "",
            "invite_code": "NOPE-CODE",
        },
    )

    assert response.status_code == 200
    assert not User.objects.filter(username="ghost").exists()
    assert "Такой код приглашения не найден" in response.content.decode()


@pytest.mark.django_db
def test_dashboard_requires_login(client):
    response = client.get(reverse("dashboard"))

    assert response.status_code == 302
    assert response.url.startswith(reverse("login"))


@pytest.mark.django_db
def test_login_success_redirects_to_dashboard(client):
    User.objects.create_user(username="loginuser", password=VALID_PASSWORD, role=User.Role.OWNER)

    response = client.post(
        reverse("login"),
        {"username": "loginuser", "password": VALID_PASSWORD},
    )

    assert response.status_code == 302
    assert response.url == reverse("dashboard")
