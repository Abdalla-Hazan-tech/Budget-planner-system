from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import SavingsGoal
from django.contrib.auth.mixins import LoginRequiredMixin

class GoalListView(LoginRequiredMixin, ListView):
    model = SavingsGoal
    template_name = 'goals/goal_list.html'
    context_object_name = 'goals'

    def get_queryset(self):
        return SavingsGoal.objects.filter(user=self.request.user)

class GoalCreateView(LoginRequiredMixin, CreateView):
    model = SavingsGoal
    template_name = 'goals/goal_form.html'
    fields = ['name', 'target_amount', 'current_amount', 'target_date', 'description']
    success_url = reverse_lazy('goal_list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

class GoalUpdateView(LoginRequiredMixin, UpdateView):
    model = SavingsGoal
    template_name = 'goals/goal_form.html'
    fields = ['name', 'target_amount', 'current_amount', 'target_date', 'description']
    success_url = reverse_lazy('goal_list')

    def get_queryset(self):
        return SavingsGoal.objects.filter(user=self.request.user)

class GoalDeleteView(LoginRequiredMixin, DeleteView):
    model = SavingsGoal
    template_name = 'goals/goal_confirm_delete.html'
    success_url = reverse_lazy('goal_list')

    def get_queryset(self):
        return SavingsGoal.objects.filter(user=self.request.user)
