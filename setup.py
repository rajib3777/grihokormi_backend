"""
Quick setup: creates admin superuser and sample data.
Run: python setup.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'grihokormi_backend.settings')
django.setup()

from accounts.models import CustomUser, ProviderProfile

# Create superuser
if not CustomUser.objects.filter(username='admin').exists():
    admin = CustomUser.objects.create_superuser(
        username='admin',
        email='admin@grihokormi.com',
        password='admin1234',
        first_name='Admin',
        last_name='User',
    )
    print("✅ Superuser created: admin / admin1234")
else:
    print("ℹ️  Admin already exists.")

# Create a sample provider
if not CustomUser.objects.filter(username='provider1').exists():
    provider = CustomUser.objects.create_user(
        username='provider1',
        email='provider@grihokormi.com',
        password='pass1234',
        first_name='রহিমা',
        last_name='বেগম',
        phone='01712345678',
        role=CustomUser.Role.PROVIDER,
    )
    ProviderProfile.objects.create(
        user=provider,
        category=ProviderProfile.Category.GRIHOKORMI,
        experience_years=5,
        bio='অভিজ্ঞ গৃহকর্মী, ৫ বছরের অভিজ্ঞতা',
        is_available=True,
    )
    print("✅ Sample provider created: provider1 / pass1234")
else:
    print("ℹ️  Provider already exists.")

# Create a sample customer
if not CustomUser.objects.filter(username='customer1').exists():
    CustomUser.objects.create_user(
        username='customer1',
        email='customer@grihokormi.com',
        password='pass1234',
        first_name='করিম',
        last_name='সাহেব',
        phone='01987654321',
        role=CustomUser.Role.CUSTOMER,
    )
    print("✅ Sample customer created: customer1 / pass1234")
else:
    print("ℹ️  Customer already exists.")

print("\n🚀 Setup complete! Run: python manage.py runserver")
print("   Admin panel: http://127.0.0.1:8000/admin/")
