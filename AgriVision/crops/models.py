from django.db import models

class Crop(models.Model):
    farmer_name = models.CharField(max_length=100)
    crop_name = models.CharField(max_length=100)
    land_area = models.FloatField()
    season = models.CharField(max_length=50)

    def __str__(self):
        return self.crop_name
