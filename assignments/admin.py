from django.contrib import admin
from django.utils.html import format_html
from .models import Assignment, Notification


class AssignmentInline(admin.StackedInline):
    model = Assignment
    can_delete = False
    extra = 0
    verbose_name = "Assign Provider"
    fields = ('provider', 'admin_notes')


@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'request_info', 'provider_info', 'assigned_at')
    search_fields = ('request__name', 'provider__username', 'provider__first_name')
    list_filter = ('assigned_at',)
    ordering = ('-assigned_at',)
    autocomplete_fields = ['provider']

    fieldsets = (
        ('অ্যাসাইনমেন্ট তথ্য', {
            'fields': ('request', 'provider', 'admin_notes'),
        }),
    )

    @admin.display(description='Service Request')
    def request_info(self, obj):
        return format_html(
            '#{} — <strong>{}</strong><br><small style="color:#888">{}</small>',
            obj.request.id, obj.request.name, obj.request.get_service_type_display()
        )

    @admin.display(description='Provider')
    def provider_info(self, obj):
        profile = getattr(obj.provider, 'provider_profile', None)
        cat = profile.get_category_display() if profile else ''
        return format_html(
            '<strong>{}</strong><br><small style="color:#888">{} | 📞 {}</small>',
            obj.provider.get_full_name() or obj.provider.username, cat, obj.provider.phone
        )


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('user', 'short_message', 'is_read', 'created_at')
    list_filter = ('is_read', 'created_at')
    search_fields = ('user__username', 'message')
    ordering = ('-created_at',)
    readonly_fields = ('user', 'message', 'created_at')

    @admin.display(description='Message')
    def short_message(self, obj):
        return obj.message[:80] + '...' if len(obj.message) > 80 else obj.message
