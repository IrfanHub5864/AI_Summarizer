from django.urls import path
from assistant.views import summarize_view
from . import views

app_name = 'assistant'

urlpatterns = [
    path('summarize/', views.summarize_view, name='summarize'),
    path('history/', views.history_view, name='history'),
    path('summary/<int:pk>/', views.summary_detail, name='summary_detail'),
     path('feedback/', views.feedback_view, name='feedback'),
    path('thank-you/', views.thank_you_view, name='thank_you'),
]
