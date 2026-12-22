from rest_framework import permissions
from rest_framework.viewsets import ModelViewSet
from .models import Order
from .serializers import OrderSerializer


class OrderViewSet(ModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if not user.is_authenticated:
            return Order.objects.none()
        if user.is_staff:
            return Order.objects.all().order_by("-id")
        return Order.objects.filter(user=user).order_by("-id")

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
