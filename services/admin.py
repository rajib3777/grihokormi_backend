from django.contrib import admin
from .models import ServiceRequest


@admin.register(ServiceRequest)
class ServiceRequestAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'phone', 'service_type_badge', 'status_badge', 'customer', 'created_at')
    list_filter = ('status', 'service_type', 'created_at')
    search_fields = ('name', 'phone', 'address', 'customer__username')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at', 'customer')
    date_hierarchy = 'created_at'

    fieldsets = (
        ('অনুরোধকারীর তথ্য', {
            'fields': ('customer', 'name', 'phone', 'address')
        }),
        ('সার্ভিস বিবরণ', {
            'fields': ('service_type', 'preferred_provider_id', 'notes')
        }),
        ('স্ট্যাটাস', {
            'fields': ('status',)
        }),
        ('টাইমস্ট্যাম্প', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    @admin.display(description='Service Type')
    def service_type_badge(self, obj):
        from django.utils.html import format_html
        colors = {
            'HOURLY': '#4361ee',
            'MONTHLY': '#06d6a0',
            'PERMANENT': '#f72585',
            'BABY_HOURLY': '#7209b7',
            'BABY_MONTHLY': '#ff9f1c',
        }
        color = colors.get(obj.service_type, '#888')
        return format_html(
            '<span style="background:{};color:white;padding:2px 8px;border-radius:12px;font-size:11px;">{}</span>',
            color, obj.get_service_type_display()
        )

    @admin.display(description='Status')
    def status_badge(self, obj):
        from django.utils.html import format_html
        colors = {
            'PENDING': '#ffc107',
            'ASSIGNED': '#28a745',
            'COMPLETED': '#17a2b8',
            'CANCELLED': '#dc3545',
        }
        color = colors.get(obj.status, '#888')
        return format_html(
            '<span style="background:{};color:white;padding:2px 10px;border-radius:12px;font-size:11px;font-weight:bold;">{}</span>',
            color, obj.get_status_display()
        )
