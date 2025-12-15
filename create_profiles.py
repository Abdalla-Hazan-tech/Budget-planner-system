import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'budget_planner.settings')
django.setup()

from django.contrib.auth import get_user_model
from users.models import Profile

User = get_user_model()

def create_profiles():
    users = User.objects.all()
    for user in users:
        Profile.objects.get_or_create(user=user)
        print(f"Profile ensuring for {user.username}")

if __name__ == "__main__":
    create_profiles()
