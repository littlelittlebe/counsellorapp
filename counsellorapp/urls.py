from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    UpcomingSessionsView, 
    RecentActivityView, 
    CounsellorProfileView, 
    CounsellorPaymentSettingsView,
    CounsellorPaymentDetailView,
    CounsellorStatusView,
    ActiveBookingView,
    RatingViewSet
)

# Create a router and register our viewsets with it.
router = DefaultRouter()
router.register(r'ratings', RatingViewSet, basename='rating')

# The API URLs are now determined automatically by the router.
urlpatterns = [
    path('', include(router.urls)),
    path('upcoming-sessions/', UpcomingSessionsView.as_view(), name='upcoming-sessions'),
    path('recent-activity/', RecentActivityView.as_view(), name='recent-activity'),
    path('counsellor-profile/', CounsellorProfileView.as_view(), name='counsellor-profile'),
    path('payment-settings/<int:user_id>/', CounsellorPaymentDetailView.as_view(), name='counsellor-payment-settings'),
    path('payment-settings/', CounsellorPaymentSettingsView.as_view(), name='payment-settings'),
    path('status/', CounsellorStatusView.as_view(), name='counsellor-status'),
    path('active-booking/', ActiveBookingView.as_view(), name='counsellor-active-booking'),
]