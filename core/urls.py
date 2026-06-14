from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('services/', views.services_list, name='services'),
    path('services/<slug:slug>/', views.service_detail, name='service_detail'),
    path('portfolio/', views.portfolio, name='portfolio'),
    path('about/', views.about, name='about'),
    path('contacts/', views.contacts, name='contacts'),
    path('lead/', views.lead_submit, name='lead_submit'),
    path('set-language/', views.set_language, name='set_language'),
]
