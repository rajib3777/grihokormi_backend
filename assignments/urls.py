from django.urls import path
from .views import MyAssignmentsView, MyNotificationsView, MarkNotificationReadView, MarkAllReadView

urlpatterns = [
    path('my-assignments/', MyAssignmentsView.as_view(), name='my-assignments'),
    path('notifications/', MyNotificationsView.as_view(), name='notifications'),
    path('notifications/<int:pk>/read/', MarkNotificationReadView.as_view(), name='mark-read'),
    path('notifications/mark-all-read/', MarkAllReadView.as_view(), name='mark-all-read'),
]
