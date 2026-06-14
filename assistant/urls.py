from django.urls import path
from . import views

urlpatterns = [
    path('generate/', views.generate, name='ai_generate'),
    path('auto/', views.autotasks, name='autotasks'),
    path('blog/', views.autoblog, name='autoblog'),
]
