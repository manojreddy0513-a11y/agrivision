from django.db import models

class FertilizerRecommendation(models.Model):
    crop_name = models.CharField(max_length=100)
    soil_type = models.CharField(max_length=100)
    nitrogen = models.FloatField()
    phosphorus = models.FloatField()
    potassium = models.FloatField()
    soil_ph = models.FloatField()
    recommendation = models.TextField(blank=True)

    def __str__(self):
        return self.crop_name
