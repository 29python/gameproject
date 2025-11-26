from django.db import models
from django.contrib.auth.models import User

# 例: ユーザープロフィール拡張
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    email_verified = models.BooleanField(default=False)

    def __str__(self):
        return self.user.username