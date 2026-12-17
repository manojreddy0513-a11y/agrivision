from django.db import models

class MarketPrice(models.Model):
    crop_name = models.CharField(max_length=100)
    market_name = models.CharField(max_length=100)
    price_per_quintal = models.FloatField()
    date = models.DateField()

    def __str__(self):
        return self.crop_name
