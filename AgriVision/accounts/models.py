from django.db import models

class UserProfile(models.Model):
    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)

    def __str__(self):
        return self.phone
