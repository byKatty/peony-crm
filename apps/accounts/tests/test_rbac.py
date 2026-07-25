import pytest
from django.urls import reverse

from apps.accounts.models import User
from apps.organizations.models import Organization

PASSWORD = "S3curePass!123"


@pytest.fixture
def org_with_team(db):
    owner = User.objects.create_user(username="owner_t", password=PASSWORD, role=User.Role.OWNER)
    org = Organization.objects.create(name="Test Org", owner=owner)
    owner.organization = org
    owner.save()

    manager = User.objects.create_user(
        username="manager_t", password=PASSWORD, role=User.Role.MANAGER, organization=org
    )
    employee = User.objects.create_user(
        username="employee_t", password=PASSWORD, role=User.Role.EMPLOYEE, organization=org
    )
    return {"org": org, "owner": owner, "manager": manager, "employee": employee}


@pytest.mark.django_db
def test_anonymous_redirected_from_team(client):
    response = client.get(reverse("team"))

    assert response.status_code == 302
    assert response.url.startswith(reverse("login"))


@pytest.mark.django_db
def test_employee_gets_403_on_team(client, org_with_team):
    client.login(username="employee_t", password=PASSWORD)

    response = client.get(reverse("team"))

    assert response.status_code == 403


@pytest.mark.django_db
def test_owner_can_access_team_and_sees_all_members(client, org_with_team):
    client.login(username="owner_t", password=PASSWORD)

    response = client.get(reverse("team"))

    assert response.status_code == 200
    body = response.content.decode()
    assert "owner_t" in body
    assert "manager_t" in body
    assert "employee_t" in body


@pytest.mark.django_db
def test_manager_can_access_team(client, org_with_team):
    client.login(username="manager_t", password=PASSWORD)

    response = client.get(reverse("team"))

    assert response.status_code == 200


@pytest.mark.django_db
@pytest.mark.parametrize("url_name", ["deals", "tasks", "chat", "analytics", "ai"])
@pytest.mark.parametrize("username", ["owner_t", "manager_t", "employee_t"])
def test_placeholder_sections_open_to_every_role(client, org_with_team, url_name, username):
    client.login(username=username, password=PASSWORD)

    response = client.get(reverse(url_name))

    assert response.status_code == 200


@pytest.mark.django_db
@pytest.mark.parametrize("url_name", ["deals", "tasks", "chat", "analytics", "ai", "team"])
def test_placeholder_and_team_sections_require_login(client, url_name):
    response = client.get(reverse(url_name))

    assert response.status_code == 302
    assert response.url.startswith(reverse("login"))
