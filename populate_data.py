import os
import django
from django.utils import timezone
from datetime import timedelta
import random

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'budget_planner.settings')
django.setup()

from django.contrib.auth import get_user_model
from categories.models import Category
from income.models import Income
from expenses.models import Expense
from budget.models import Budget
from goals.models import SavingsGoal

User = get_user_model()

def populate_data():
    username = "Abdalla"
    # Create or get user
    try:
        user = User.objects.get(username=username)
        print(f"User {username} already exists.")
    except User.DoesNotExist:
        user = User.objects.create_user(username=username, email="abdalla@example.com", password="password123")
        print(f"User {username} created.")

    # Create Categories
    income_categories = ['Salary', 'Freelance', 'Investments']
    expense_categories = ['Food', 'Rent', 'Utilities', 'Entertainment', 'Transport']
    
    cats = {}

    print("Creating Categories...")
    for name in income_categories:
        cat, created = Category.objects.get_or_create(user=user, name=name, type='income', defaults={'icon': 'fa-solid fa-money-bill'})
        cats[name] = cat
        
    for name in expense_categories:
        cat, created = Category.objects.get_or_create(user=user, name=name, type='expense', defaults={'icon': 'fa-solid fa-cart-shopping'})
        cats[name] = cat

    # Create Income
    print("Creating Income...")
    Income.objects.create(user=user, category=cats['Salary'], amount=5000, date=timezone.now().date(), description="Monthly Salary")
    Income.objects.create(user=user, category=cats['Freelance'], amount=1200, date=timezone.now().date() - timedelta(days=5), description="Project X")

    # Create Expenses
    print("Creating Expenses...")
    Expense.objects.create(user=user, category=cats['Rent'], amount=1500, date=timezone.now().date() - timedelta(days=2), description="Monthly Rent")
    Expense.objects.create(user=user, category=cats['Food'], amount=150, date=timezone.now().date(), description="Groceries")
    Expense.objects.create(user=user, category=cats['Utilities'], amount=200, date=timezone.now().date() - timedelta(days=10), description="Electricity and Water")

    # Create Budget
    print("Creating Budget...")
    current_month = timezone.now().date().replace(day=1)
    Budget.objects.get_or_create(user=user, month=current_month, defaults={'total_budget': 3000})

    # Create Goals
    print("Creating Goals...")
    SavingsGoal.objects.create(user=user, name="New Car", target_amount=20000, current_amount=5000, target_date=timezone.now().date() + timedelta(days=365), description="Saving for a Tesla")
    
    print("Data population complete!")

if __name__ == "__main__":
    populate_data()
