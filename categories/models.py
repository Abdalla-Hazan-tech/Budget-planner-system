from django.db import models
from django.conf import settings

class Category(models.Model):
    """
    Category model for income and expenses.
    """
    TYPE_CHOICES = (
        ('income', 'Income'),
        ('expense', 'Expense'),
    )

    name = models.CharField(max_length=100)
    type = models.CharField(max_length=7, choices=TYPE_CHOICES, default='expense')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='categories')
    icon = models.CharField(max_length=50, blank=True, help_text="FontAwesome class (e.g., 'fa-solid fa-home')")

    class Meta:
        verbose_name_plural = 'Categories'
        unique_together = ('user', 'name', 'type')

    def __str__(self):
        return f"{self.name} ({self.get_type_display()})"
