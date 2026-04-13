from django.urls import path
from . import views

urlpatterns = [
    # URL ini akan menjadi: /api/send-email/
    path('send-email/', views.send_contact_email, name='send_contact_email'),
]