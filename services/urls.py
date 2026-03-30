from django.urls import path
from .views import CreateServiceRequestView, MyServiceRequestsView

urlpatterns = [
    path('request/', CreateServiceRequestView.as_view(), name='create-request'),
    path('my-requests/', MyServiceRequestsView.as_view(), name='my-requests'),
]
