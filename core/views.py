from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from income.models import Income
from expenses.models import Expense
from budget.models import Budget
from django.db.models import Sum
from django.utils import timezone

@login_required
def dashboard(request):
    today = timezone.now().date()
    current_month = today.replace(day=1)
    
    # Calculate totals for the current month
    total_income = Income.objects.filter(
        user=request.user, 
        date__year=today.year, 
        date__month=today.month
    ).aggregate(Sum('amount'))['amount__sum'] or 0
    
    total_expenses = Expense.objects.filter(
        user=request.user, 
        date__year=today.year, 
        date__month=today.month
    ).aggregate(Sum('amount'))['amount__sum'] or 0
    
    balance = total_income - total_expenses
    
    # Recent transactions
    recent_incomes = Income.objects.filter(user=request.user).order_by('-date')[:5]
    recent_expenses = Expense.objects.filter(user=request.user).order_by('-date')[:5]
    
    context = {
        'total_income': total_income,
        'total_expenses': total_expenses,
        'balance': balance,
        'recent_incomes': recent_incomes,
        'recent_expenses': recent_expenses,
    }
    return render(request, 'core/dashboard.html', context)
