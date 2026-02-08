from django.urls import path
from .views import (
    BookingCreateView,
    BookingListView,
    WorkerAcceptBookingView,
    WorkerCompleteBookingView,
)

urlpatterns = [
    path("", BookingListView.as_view()),
    path("create/", BookingCreateView.as_view()),
    path("accept/<int:pk>/", WorkerAcceptBookingView.as_view()),
    path("complete/<int:pk>/", WorkerCompleteBookingView.as_view()),
]