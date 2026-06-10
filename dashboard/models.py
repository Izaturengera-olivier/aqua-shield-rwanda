from django.db import models


class FloodZone(models.Model):
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    risk_level = models.CharField(max_length=30, choices=[
        ('High', 'High'),
        ('Medium', 'Medium'),
        ('Low', 'Low'),
    ])
    coordinates = models.JSONField(default=list)

    def __str__(self):
        return f'{self.name} ({self.risk_level})'


class WaterPoint(models.Model):
    name = models.CharField(max_length=120)
    status = models.CharField(max_length=40, choices=[
        ('Safe', 'Safe'),
        ('Unsafe', 'Unsafe'),
        ('At risk', 'At risk'),
    ])
    latitude = models.FloatField()
    longitude = models.FloatField()
    description = models.TextField(blank=True)

    def __str__(self):
        return f'{self.name} - {self.status}'


class CommunityReport(models.Model):
    REPORT_TYPES = [
        ('Flood', 'Flood'),
        ('Blocked drainage', 'Blocked drainage'),
        ('Water contamination', 'Water contamination'),
    ]
    report_type = models.CharField(max_length=40, choices=REPORT_TYPES)
    location = models.CharField(max_length=160)
    latitude = models.FloatField()
    longitude = models.FloatField()
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.report_type} at {self.location}'


class EmergencyAlert(models.Model):
    message = models.CharField(max_length=250)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.message
