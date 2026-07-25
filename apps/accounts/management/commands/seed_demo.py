from django.core.management.base import BaseCommand

from apps.accounts.models import User
from apps.organizations.models import Organization, Tariff

ADMIN_PASSWORD = "PeonyAdmin2025!"
DEMO_PASSWORD = "PeonyDemo2025!"

TARIFFS = {
    "Бутон": {
        "price": 990,
        "max_employees": 3,
        "features": ["Сделки и задачи", "Базовая аналитика", "Роли: владелец / сотрудник"],
    },
    "Цветение": {
        "price": 2490,
        "max_employees": 15,
        "features": ["Командный чат", "Полная аналитика и дашборды", "Роль «менеджер»"],
    },
    "Пион": {
        "price": 4990,
        "max_employees": None,
        "features": ["Сотрудники без ограничений", "Несколько владельцев", "AI-ассистент (скоро)"],
    },
}


class Command(BaseCommand):
    help = "Сидирует тарифы, демо-организацию и 4 демо-аккаунта (admin + owner/manager/employee)."

    def handle(self, *args, **options):
        for name, data in TARIFFS.items():
            Tariff.objects.get_or_create(
                name=name,
                defaults={
                    "price": data["price"],
                    "max_employees": data["max_employees"],
                    "features": data["features"],
                },
            )
        self.stdout.write(self.style.SUCCESS(f"Тарифы готовы ({len(TARIFFS)})"))

        admin, admin_created = User.objects.get_or_create(
            username="admin",
            defaults={"is_staff": True, "is_superuser": True, "role": User.Role.OWNER},
        )
        if admin_created:
            admin.set_password(ADMIN_PASSWORD)
            admin.save()

        owner, owner_created = User.objects.get_or_create(
            username="owner_demo",
            defaults={"role": User.Role.OWNER},
        )
        if owner_created:
            owner.set_password(DEMO_PASSWORD)
            owner.save()

        org, _ = Organization.objects.get_or_create(
            name="Демо-студия декора",
            defaults={"owner": owner, "tariff": Tariff.objects.get(name="Цветение")},
        )
        if owner.organization_id != org.id:
            owner.organization = org
            owner.save()

        manager, manager_created = User.objects.get_or_create(
            username="manager_demo",
            defaults={"role": User.Role.MANAGER, "organization": org},
        )
        if manager_created:
            manager.set_password(DEMO_PASSWORD)
            manager.save()

        employee, employee_created = User.objects.get_or_create(
            username="employee_demo",
            defaults={"role": User.Role.EMPLOYEE, "organization": org},
        )
        if employee_created:
            employee.set_password(DEMO_PASSWORD)
            employee.save()

        self.stdout.write(self.style.SUCCESS("Демо-аккаунты готовы:"))
        self.stdout.write(f"  admin          / {ADMIN_PASSWORD}   — суперюзер, доступ в /admin/")
        self.stdout.write(f"  owner_demo     / {DEMO_PASSWORD}   — роль owner, организация «{org.name}»")
        self.stdout.write(f"  manager_demo   / {DEMO_PASSWORD}   — роль manager")
        self.stdout.write(f"  employee_demo  / {DEMO_PASSWORD}   — роль employee")
        self.stdout.write(f"  Код приглашения организации: {org.invite_code}")
