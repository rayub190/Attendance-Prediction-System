from django.urls import path
from . import views

app_name = 'prediction'

urlpatterns = [
    path('', views.home, name='home'),
    path('predict/', views.predict_view, name='predict'),
    path('api/predict/', views.predict_attendance, name='predict_attendance'),
    path('analysis/', views.analysis_view, name='analysis'),
    path('about/', views.about_view, name='about'),
]
