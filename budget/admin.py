from django.contrib import admin
from .models import Budget, CategoryLimit

class CategoryLimitInline(admin.TabularInline):
    model = CategoryLimit
    extra = 1

@admin.register(Budget)
class BudgetAdmin(admin.ModelAdmin):
    list_display = ('user', 'month', 'total_budget')
    list_filter = ('month', 'user')
    inlines = [CategoryLimitInline]
