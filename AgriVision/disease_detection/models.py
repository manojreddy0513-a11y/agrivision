from django.db import models

class DiseaseReport(models.Model):
    crop_name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='disease_images/')
    description = models.TextField(blank=True)
    detected_disease = models.CharField(max_length=150, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.crop_name
