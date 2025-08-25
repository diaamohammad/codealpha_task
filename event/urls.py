from django.urls import path
from .views import EventListView, EventDetailView, RegisterView, UserRegistrationsView, CancelRegistrationView

urlpatterns = [
    path('events/', EventListView.as_view(), name='event-list'),
    path('events/<int:pk>/', EventDetailView.as_view(), name='event-detail'),
    path('register/', RegisterView.as_view(), name='register'),
    path('registrations/', UserRegistrationsView.as_view(), name='user-registrations'),
    path('registrations/<int:pk>/', CancelRegistrationView.as_view(), name='cancel-registration'),
   
]