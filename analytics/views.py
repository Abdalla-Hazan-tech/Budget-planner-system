from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from income.models import Income
from expenses.models import Expense
from budget.models import Budget
from django.db.models import Sum
from django.utils import timezone
import json

class AnalyticsDashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'analytics/analytics_dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        today = timezone.now().date()
        
        # Total Income vs Expenses (This Year)
        monthly_income = []
        monthly_expenses = []
        months = []
        
        for i in range(1, 13):
            # Simple aggregation per month for current year
            inc = Income.objects.filter(user=user, date__year=today.year, date__month=i).aggregate(Sum('amount'))['amount__sum'] or 0
            exp = Expense.objects.filter(user=user, date__year=today.year, date__month=i).aggregate(Sum('amount'))['amount__sum'] or 0
            monthly_income.append(float(inc))
            monthly_expenses.append(float(exp))
            months.append(f"Month {i}")

        context['income_data'] = json.dumps(monthly_income)
        context['expense_data'] = json.dumps(monthly_expenses)
        context['months'] = json.dumps(months)
        
        # Category Breakdown
        expense_categories = Expense.objects.filter(user=user, date__year=today.year).values('category__name').annotate(total=Sum('amount'))
        cat_labels = [item['category__name'] for item in expense_categories if item['category__name']]
        cat_data = [float(item['total']) for item in expense_categories if item['category__name']]
        
        context['cat_labels'] = json.dumps(cat_labels)
        context['cat_data'] = json.dumps(cat_data)
        
        return context
