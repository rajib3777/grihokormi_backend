from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from .models import CustomUser, ProviderProfile


class ProviderProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProviderProfile
        fields = ['category', 'experience_years', 'bio', 'photo', 'is_available', 'national_id', 'address']


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)
    password2 = serializers.CharField(write_only=True)
    # Provider-only optional fields
    category = serializers.ChoiceField(choices=ProviderProfile.Category.choices, required=False)
    experience_years = serializers.IntegerField(required=False, default=0)
    bio = serializers.CharField(required=False, allow_blank=True)
    national_id = serializers.CharField(required=False, allow_blank=True)

    class Meta:
        model = CustomUser
        fields = ['username', 'first_name', 'last_name', 'email', 'phone', 'role',
                  'password', 'password2', 'category', 'experience_years', 'bio', 'national_id']

    def validate(self, data):
        if data['password'] != data.pop('password2'):
            raise serializers.ValidationError({"password": "Passwords do not match."})
        return data

    def create(self, validated_data):
        category = validated_data.pop('category', ProviderProfile.Category.GRIHOKORMI)
        experience_years = validated_data.pop('experience_years', 0)
        bio = validated_data.pop('bio', '')
        national_id = validated_data.pop('national_id', '')

        user = CustomUser.objects.create_user(**validated_data)

        if user.role == CustomUser.Role.PROVIDER:
            ProviderProfile.objects.create(
                user=user,
                category=category,
                experience_years=experience_years,
                bio=bio,
                national_id=national_id,
            )
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(username=data['username'], password=data['password'])
        if not user:
            raise serializers.ValidationError("Invalid credentials.")
        if not user.is_active:
            raise serializers.ValidationError("Account is disabled.")
        data['user'] = user
        return data


class UserSerializer(serializers.ModelSerializer):
    provider_profile = ProviderProfileSerializer(read_only=True)

    class Meta:
        model = CustomUser
        fields = ['id', 'username', 'first_name', 'last_name', 'email', 'phone', 'role', 'provider_profile', 'is_staff']
