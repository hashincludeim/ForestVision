from django.shortcuts import render
from .models import Team


def home(request):  # Changed from 'context' to 'request'
    """Homepage view"""
    forest = Team.objects.filter(is_nottingham_forest=True).first()
    
    context = {
        'forest': forest,
        'page_title': 'Forest Vision - Advanced Football Analytics'
    }
    
    return render(request, 'forestvision/home.html', context)