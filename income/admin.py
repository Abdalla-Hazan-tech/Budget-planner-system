from django.contrib import admin
from .models import Income

@admin.register(Income)
class IncomeAdmin(admin.ModelAdmin):
    list_display = ('user', 'amount', 'category', 'date', 'is_recurring')
    list_filter = ('date', 'is_recurring', 'category')
    search_fields = ('description', 'user__username')
