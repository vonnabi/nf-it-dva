from django.urls import path

from . import views

urlpatterns = [
    path('', views.blog_admin, name='blog_admin'),
    path('new/', views.blog_create, name='blog_create'),
    path('generate/', views.blog_generate, name='blog_generate'),
    path('<int:pk>/', views.blog_edit, name='blog_edit'),
    path('<int:pk>/delete/', views.blog_delete, name='blog_delete'),
]
