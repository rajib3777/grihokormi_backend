from django.db import models
from django.conf import settings
from services.models import ServiceRequest


class Notification(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='notifications'
    )
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'নোটিফিকেশন'
        verbose_name_plural = 'নোটিফিকেশনসমূহ'

    def __str__(self):
        status = '✅' if self.is_read else '🔔'
        return f"{status} {self.user.username}: {self.message[:60]}"


class Assignment(models.Model):
    request = models.OneToOneField(
        ServiceRequest,
        on_delete=models.CASCADE,
        related_name='assignment'
    )
    provider = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='assignments',
        limit_choices_to={'role': 'PROVIDER'}
    )
    admin_notes = models.TextField(blank=True, help_text='অ্যাডমিনের মন্তব্য (ঐচ্ছিক)')
    assigned_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'অ্যাসাইনমেন্ট'
        verbose_name_plural = 'অ্যাসাইনমেন্টসমূহ'

    def __str__(self):
        return f"Request #{self.request.id} → {self.provider.get_full_name() or self.provider.username}"

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)

        if is_new:
            # Update service request status
            self.request.status = ServiceRequest.Status.ASSIGNED
            self.request.save(update_fields=['status'])

            # Notify provider
            provider_name = self.request.name
            service = self.request.get_service_type_display()
            Notification.objects.create(
                user=self.provider,
                message=f"নতুন কাজ অ্যাসাইন হয়েছে! অনুরোধকারী: {provider_name}, সার্ভিস: {service}"
            )

            # Notify customer
            worker_name = self.provider.get_full_name() or self.provider.username
            Notification.objects.create(
                user=self.request.customer,
                message=f"আপনার অনুরোধের জন্য কর্মী নির্বাচন করা হয়েছে। কর্মীর নাম: {worker_name} (ফোন: {self.provider.phone})"
            )
