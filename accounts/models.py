from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    class Role(models.TextChoices):
        CUSTOMER = 'CUSTOMER', 'Customer'
        PROVIDER = 'PROVIDER', 'Provider'
        ADMIN = 'ADMIN', 'Admin'

    role = models.CharField(max_length=20, choices=Role.choices, default=Role.CUSTOMER)
    phone = models.CharField(max_length=15, blank=True)

    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.role})"

    @property
    def is_customer(self):
        return self.role == self.Role.CUSTOMER

    @property
    def is_admin(self):
        return self.role == self.Role.ADMIN or self.is_staff


class ProviderProfile(models.Model):
    class Category(models.TextChoices):
        GRIHOKORMI = 'GRIHOKORMI', 'গৃহকর্মী'
        BABY_SITTER = 'BABY_SITTER', 'বেবি সিটার'

    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='provider_profile')
    category = models.CharField(max_length=20, choices=Category.choices, default=Category.GRIHOKORMI)
    experience_years = models.PositiveIntegerField(default=0)
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to='providers/', blank=True, null=True)
    is_available = models.BooleanField(default=True)
    national_id = models.CharField(max_length=30, blank=True)
    address = models.TextField(blank=True)

    def __str__(self):
        return f"{self.user.get_full_name()} — {self.get_category_display()}"
