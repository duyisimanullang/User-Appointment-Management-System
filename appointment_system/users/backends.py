from django.contrib.auth.backends import BaseBackend
from .models import User

class UsernameBackend(BaseBackend):
    def authenticate(self, request, username=None, **kwargs):
        user, created = User.objects.get_or_create(username=username, defaults={'preferred_timezone': 'UTC'})
        return user

    def get_user(self, user_id):
        try:
            return User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return None
