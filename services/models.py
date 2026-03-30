from django.db import models
from django.conf import settings


class ServiceRequest(models.Model):
    class ServiceType(models.TextChoices):
        HOURLY = 'HOURLY', 'আওয়ারলি গৃহকর্মী'
        MONTHLY = 'MONTHLY', 'মান্থলি গৃহকর্মী'
        PERMANENT = 'PERMANENT', 'পার্মানেন্ট গৃহকর্মী'
        BABY_HOURLY = 'BABY_HOURLY', 'বেবি সিটার (আওয়ারলি)'
        BABY_MONTHLY = 'BABY_MONTHLY', 'বেবি সিটার (মান্থলি/পার্মানেন্ট)'

    class Status(models.TextChoices):
        PENDING = 'PENDING', '⏳ অপেক্ষারত'
        ASSIGNED = 'ASSIGNED', '✅ অ্যাসাইন হয়েছে'
        COMPLETED = 'COMPLETED', '🎉 সম্পন্ন'
        CANCELLED = 'CANCELLED', '❌ বাতিল'

    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='service_requests',
        limit_choices_to={'role': 'CUSTOMER'}
    )
    service_type = models.CharField(max_length=20, choices=ServiceType.choices)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    notes = models.TextField(blank=True)
    preferred_provider_id = models.CharField(max_length=20, blank=True, help_text='আগের কর্মীর আইডি (ঐচ্ছিক)')
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'সার্ভিস রিকোয়েস্ট'
        verbose_name_plural = 'সার্ভিস রিকোয়েস্টসমূহ'

    def __str__(self):
        return f"#{self.pk} — {self.name} → {self.get_service_type_display()} [{self.get_status_display()}]"
