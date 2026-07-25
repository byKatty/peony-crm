from django import forms
from django.contrib.auth.forms import UserCreationForm

from apps.organizations.models import Organization

from .models import User


class RegistrationForm(UserCreationForm):
    # Exactly one of these two is required — enforced in clean(), not via
    # required=True, since which one is mandatory depends on the other.
    organization_name = forms.CharField(
        max_length=200,
        required=False,
        label="Название организации",
        help_text="Заполните, если создаёте новую организацию",
    )
    invite_code = forms.CharField(
        max_length=20,
        required=False,
        label="Код приглашения",
        help_text="Заполните, если присоединяетесь к существующей организации",
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["email"].required = False

    def clean(self):
        cleaned_data = super().clean()
        invite_code = (cleaned_data.get("invite_code") or "").strip()
        organization_name = (cleaned_data.get("organization_name") or "").strip()

        if invite_code:
            if not Organization.objects.filter(invite_code=invite_code).exists():
                self.add_error("invite_code", "Такой код приглашения не найден.")
        elif not organization_name:
            self.add_error(
                "organization_name",
                "Укажите название организации или введите код приглашения.",
            )

        cleaned_data["invite_code"] = invite_code
        cleaned_data["organization_name"] = organization_name
        return cleaned_data
