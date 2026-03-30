from rest_framework import generics, serializers, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Assignment, Notification
from services.models import ServiceRequest


class AssignmentSerializer(serializers.ModelSerializer):
    request_id = serializers.IntegerField(source='request.id', read_only=True)
    customer_name = serializers.CharField(source='request.name', read_only=True)
    service_type = serializers.CharField(source='request.get_service_type_display', read_only=True)
    address = serializers.CharField(source='request.address', read_only=True)
    phone = serializers.CharField(source='request.phone', read_only=True)

    class Meta:
        model = Assignment
        fields = ['id', 'request_id', 'customer_name', 'service_type', 'address', 'phone', 'admin_notes', 'assigned_at']


class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = ['id', 'message', 'is_read', 'created_at']


class MyAssignmentsView(generics.ListAPIView):
    """For providers: see all their assigned jobs."""
    serializer_class = AssignmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Assignment.objects.filter(provider=self.request.user).select_related('request')


class MyNotificationsView(generics.ListAPIView):
    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user)


class MarkNotificationReadView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def patch(self, request, pk):
        try:
            notif = Notification.objects.get(pk=pk, user=request.user)
            notif.is_read = True
            notif.save()
            return Response({'status': 'ok'})
        except Notification.DoesNotExist:
            return Response({'error': 'Not found'}, status=404)


class MarkAllReadView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def patch(self, request):
        Notification.objects.filter(user=request.user, is_read=False).update(is_read=True)
        return Response({'status': 'ok'})
