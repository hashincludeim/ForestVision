from django.db import models
from django.utils import timezone


class Team(models.Model):
    """Football team model"""
    
    # API Integration
    api_id = models.IntegerField(unique=True, null=True, blank=True)
    
    # Basic Info
    name = models.CharField(max_length=100)
    short_name = models.CharField(max_length=50, blank=True)
    logo_url = models.URLField(blank=True)
    
    # Details
    founded_year = models.IntegerField(null=True, blank=True)
    venue_name = models.CharField(max_length=200, blank=True)
    venue_capacity = models.IntegerField(null=True, blank=True)
    city = models.CharField(max_length=100, blank=True)
    country = models.CharField(max_length=100)
    
    # Special flag for our main team
    is_nottingham_forest = models.BooleanField(default=False)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Teams'
    
    def __str__(self):
        return self.name