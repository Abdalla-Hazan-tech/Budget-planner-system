from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Income
from django.contrib.auth.mixins import LoginRequiredMixin

class IncomeListView(LoginRequiredMixin, ListView):
    model = Income
    template_name = 'income/income_list.html'
    context_object_name = 'incomes'

    def get_queryset(self):
        return Income.objects.filter(user=self.request.user)

class IncomeCreateView(LoginRequiredMixin, CreateView):
    model = Income
    template_name = 'income/income_form.html'
    fields = ['category', 'amount', 'date', 'description', 'is_recurring', 'recurrence_interval']
    success_url = reverse_lazy('income_list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

class IncomeUpdateView(LoginRequiredMixin, UpdateView):
    model = Income
    template_name = 'income/income_form.html'
    fields = ['category', 'amount', 'date', 'description', 'is_recurring', 'recurrence_interval']
    success_url = reverse_lazy('income_list')

    def get_queryset(self):
        return Income.objects.filter(user=self.request.user)

class IncomeDeleteView(LoginRequiredMixin, DeleteView):
    model = Income
    template_name = 'income/income_confirm_delete.html'
    success_url = reverse_lazy('income_list')

    def get_queryset(self):
        return Income.objects.filter(user=self.request.user)
