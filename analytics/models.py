from django.db import models
from django.conf import settings

# Create your models here.
# For now we can have a placeholder model or just leave it empty with comments
# to avoid "no such table" errors if we add it to admin later without migrations.

class AnalyticsReport(models.Model):
    name = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    data = models.JSONField(default=dict)

    def __str__(self):
        return self.name
