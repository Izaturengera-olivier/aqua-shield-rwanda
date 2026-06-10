from django.core.management.base import BaseCommand
from dashboard.models import FloodZone, WaterPoint, CommunityReport, EmergencyAlert


class Command(BaseCommand):
    help = 'Seed initial Kigali flood zones, water points, reports, and alerts.'

    def handle(self, *args, **options):
        FloodZone.objects.all().delete()
        WaterPoint.objects.all().delete()
        CommunityReport.objects.all().delete()
        EmergencyAlert.objects.all().delete()

        zones = [
            {
                'name': 'Nyamirambo Flood Corridor',
                'description': 'High-risk area along the Nyabugogo and Nyabugogo tributaries.',
                'risk_level': 'High',
                'coordinates': [[-1.949, 30.061], [-1.953, 30.065], [-1.955, 30.057], [-1.951, 30.054]],
            },
            {
                'name': 'Kimihurura Lowland',
                'description': 'Medium risk area prone to runoff and drainage clogging.',
                'risk_level': 'Medium',
                'coordinates': [[-1.965, 30.089], [-1.968, 30.094], [-1.971, 30.091], [-1.968, 30.085]],
            },
            {
                'name': 'Gikondo Riverbank',
                'description': 'Critical riverbank zone near informal settlements.',
                'risk_level': 'High',
                'coordinates': [[-1.967, 30.045], [-1.971, 30.051], [-1.973, 30.046], [-1.969, 30.041]],
            },
        ]

        for zone in zones:
            FloodZone.objects.create(**zone)

        water_points = [
            {
                'name': 'Kigali Safe Water Station 1',
                'status': 'Safe',
                'latitude': -1.957,
                'longitude': 30.091,
                'description': 'Operational public tap with safe water certification.',
            },
            {
                'name': 'Nyamirambo Community Well',
                'status': 'Unsafe',
                'latitude': -1.953,
                'longitude': 30.062,
                'description': 'Well subject to runoff contamination after heavy rain.',
            },
            {
                'name': 'Gikondo Distribution Point',
                'status': 'At risk',
                'latitude': -1.968,
                'longitude': 30.048,
                'description': 'Temporary water point that needs filtration support.',
            },
        ]

        for point in water_points:
            WaterPoint.objects.create(**point)

        reports = [
            {
                'report_type': 'Flood',
                'location': 'Nyamirambo junction',
                'latitude': -1.952,
                'longitude': 30.063,
                'notes': 'Road blockage following overnight storms.',
            },
            {
                'report_type': 'Blocked drainage',
                'location': 'Kimihurura lowland',
                'latitude': -1.967,
                'longitude': 30.092,
                'notes': 'Trash and sediment clogging the drainage channel.',
            },
            {
                'report_type': 'Water contamination',
                'location': 'Gikondo river side',
                'latitude': -1.969,
                'longitude': 30.047,
                'notes': 'Cloudy water after heavy rain event.',
            },
        ]

        for report in reports:
            CommunityReport.objects.create(**report)

        alerts = [
            {'message': 'Flood warning issued for Nyamirambo and Gikondo zones.', 'active': True},
            {'message': 'Safe water distribution scheduled in Kigali sectors tomorrow.', 'active': True},
            {'message': 'Community volunteers requested for riverbank tree planting.', 'active': False},
        ]

        for alert in alerts:
            EmergencyAlert.objects.create(**alert)

        self.stdout.write(self.style.SUCCESS('Seeded AquaShield Kigali sample data.'))
