from django.urls import path
from .views import ServiceListCreateView

urlpatterns = [
    path("services/", ServiceListCreateView.as_view(), name="service_list_create"),
]