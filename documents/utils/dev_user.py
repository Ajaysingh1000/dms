from django.contrib.auth import get_user_model

User = get_user_model()

def get_dev_user():
    return User.objects.first()
