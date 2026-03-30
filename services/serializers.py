from rest_framework import serializers
from .models import ServiceRequest


class ServiceRequestSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    service_type_display = serializers.CharField(source='get_service_type_display', read_only=True)
    assigned_provider = serializers.SerializerMethodField()

    class Meta:
        model = ServiceRequest
        fields = [
            'id', 'service_type', 'service_type_display', 'name', 'phone', 'address',
            'notes', 'preferred_provider_id', 'status', 'status_display',
            'assigned_provider', 'created_at', 'updated_at'
        ]
        read_only_fields = ['status', 'created_at', 'updated_at']

    def get_assigned_provider(self, obj):
        if hasattr(obj, 'assignment') and obj.assignment:
            provider = obj.assignment.provider
            profile = getattr(provider, 'provider_profile', None)
            request = self.context.get('request')
            photo_url = None
            if profile and profile.photo:
                photo_url = request.build_absolute_uri(profile.photo.url) if request else profile.photo.url

            return {
                'id': provider.id,
                'unique_id': f"GK-{1000 + provider.id}",
                'name': provider.get_full_name() or provider.username,
                'phone': provider.phone,
                'category': profile.get_category_display() if profile else '',
                'experience_years': profile.experience_years if profile else 0,
                'national_id': profile.national_id if profile else '',
                'photo': photo_url,
            }
        return None

    def create(self, validated_data):
        validated_data['customer'] = self.context['request'].user
        return super().create(validated_data)
