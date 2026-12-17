from django.shortcuts import render
from farmers.models import Farmer
from crops.models import Crop
from disease_detection.models import DiseaseReport
from fertilizer.models import FertilizerRecommendation
from market_prices.models import MarketPrice


def analytics_dashboard(request):
    context = {
        'total_farmers': Farmer.objects.count(),
        'total_crops': Crop.objects.count(),
        'total_disease_reports': DiseaseReport.objects.count(),
        'total_fertilizer_reports': FertilizerRecommendation.objects.count(),
        'total_market_prices': MarketPrice.objects.count(),
    }

    return render(request, 'farm_analytics/dashboard.html', context)
