from django.contrib import admin
from .models import Expense

@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ('user', 'amount', 'category', 'date', 'is_recurring')
    list_filter = ('date', 'is_recurring', 'category')
    search_fields = ('description', 'user__username')
