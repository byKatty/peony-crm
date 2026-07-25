import secrets

from django.conf import settings
from django.db import models


def generate_invite_code() -> str:
    return secrets.token_urlsafe(6)


class Tariff(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    max_employees = models.PositiveIntegerField(
        null=True, blank=True, help_text="Пусто — без ограничений"
    )
    features = models.JSONField(default=list, blank=True)

    def __str__(self):
        return self.name


class Organization(models.Model):
    name = models.CharField(max_length=200)
    # PROTECT: deleting the owning user must not silently orphan (or cascade-delete)
    # the organization — ownership has to be transferred or the org removed first.
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="owned_organizations",
    )
    invite_code = models.CharField(max_length=20, unique=True, default=generate_invite_code)
    tariff = models.ForeignKey(
        Tariff,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="organizations",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
