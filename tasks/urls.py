from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('login/', auth_views.LoginView.as_view(template_name='cabinet/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    # админ
    path('tasks/', views.task_list, name='task_list'),
    path('tasks/actions/', views.task_bulk_action, name='task_bulk_action'),
    path('tasks/new/', views.task_create, name='task_create'),
    path('tasks/<int:pk>/', views.task_detail, name='task_detail'),
    path('inbox/', views.inbox, name='inbox'),
    path('settings/', views.site_settings_view, name='site_settings'),
    path('team/', views.team, name='team'),
    path('team/<int:pk>/edit/', views.employee_edit, name='employee_edit'),
    path('team/<int:pk>/delete/', views.employee_delete, name='employee_delete'),
    # профиль (общий для админа и сотрудника)
    path('profile/', views.profile, name='profile'),
    # сотрудник
    path('my/', views.my_tasks, name='my_tasks'),
    path('my/actions/', views.my_tasks_bulk_action, name='my_tasks_bulk_action'),
    path('my/<int:pk>/', views.my_task_detail, name='my_task_detail'),
    path('check/<int:pk>/', views.toggle_item, name='toggle_item'),
]
