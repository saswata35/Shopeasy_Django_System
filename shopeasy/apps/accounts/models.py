from django.contrib.auth.models import AbstractUser  # type: ignore[reportMissingImports]
from django.db import models  # type: ignore[reportMissingImports]


class User(AbstractUser):
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    def __str__(self):
        return self.email