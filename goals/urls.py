from django.urls import path
from . import views

urlpatterns = [
    path('', views.GoalListView.as_view(), name='goal_list'),
    path('add/', views.GoalCreateView.as_view(), name='goal_add'),
    path('<int:pk>/edit/', views.GoalUpdateView.as_view(), name='goal_edit'),
    path('<int:pk>/delete/', views.GoalDeleteView.as_view(), name='goal_delete'),
]
