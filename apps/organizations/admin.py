from django.contrib import admin

from .models import Organization, Tariff


@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = ("name", "owner", "tariff", "invite_code", "created_at")
    list_filter = ("tariff",)
    search_fields = ("name", "invite_code")
    readonly_fields = ("invite_code", "created_at")


@admin.register(Tariff)
class TariffAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "max_employees")
