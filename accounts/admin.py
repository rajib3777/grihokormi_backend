from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, ProviderProfile


class ProviderProfileInline(admin.StackedInline):
    model = ProviderProfile
    can_delete = False
    verbose_name = 'Provider Profile'
    fields = ('category', 'experience_years', 'bio', 'photo', 'national_id', 'address', 'is_available')
    extra = 0


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'get_full_name', 'phone', 'role', 'is_active', 'date_joined')
    list_filter = ('role', 'is_active', 'is_staff')
    search_fields = ('username', 'first_name', 'last_name', 'email', 'phone')
    ordering = ('-date_joined',)

    fieldsets = UserAdmin.fieldsets + (
        ('Extra Info', {'fields': ('role', 'phone')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Extra Info', {'fields': ('first_name', 'last_name', 'email', 'phone', 'role')}),
    )

    def get_inline_instances(self, request, obj=None):
        if obj and obj.role == CustomUser.Role.PROVIDER:
            return [ProviderProfileInline(self.model, self.admin_site)]
        return []


@admin.register(ProviderProfile)
class ProviderProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'category', 'experience_years', 'is_available')
    list_filter = ('category', 'is_available')
    search_fields = ('user__username', 'user__first_name', 'user__last_name')
    list_editable = ('is_available',)
