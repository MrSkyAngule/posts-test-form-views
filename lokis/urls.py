from django.urls import path
from . import views

urlpatterns = [
    path('', views.main, name='home'),
    path('koliks', views.file_upload, name='role'),
]