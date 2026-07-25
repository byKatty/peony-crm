from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import redirect, render

from apps.organizations.models import Organization

from .decorators import role_required
from .forms import RegistrationForm
from .models import User


def home_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    return redirect("login")


def register_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            invite_code = form.cleaned_data["invite_code"]
            with transaction.atomic():
                user = form.save(commit=False)
                if invite_code:
                    org = Organization.objects.get(invite_code=invite_code)
                    user.role = User.Role.EMPLOYEE
                    user.organization = org
                    user.save()
                else:
                    user.role = User.Role.OWNER
                    user.save()
                    org = Organization.objects.create(
                        name=form.cleaned_data["organization_name"],
                        owner=user,
                    )
                    user.organization = org
                    user.save()
            login(request, user)
            return redirect("dashboard")
    else:
        form = RegistrationForm()

    return render(request, "accounts/register.html", {"form": form})


@login_required
def dashboard_view(request):
    return render(request, "app/dashboard.html")


@login_required
@role_required(User.Role.OWNER, User.Role.MANAGER)
def team_view(request):
    members = request.user.organization.members.order_by("username")
    return render(request, "app/team.html", {"members": members})


@login_required
def placeholder_view(request, section_title):
    return render(request, "app/placeholder.html", {"section_title": section_title})
