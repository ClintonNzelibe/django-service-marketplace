from rest_framework import generics, permissions
from .models import Booking
from .serializers import BookingSerializer
from rest_framework.response import Response
from payments.models import WorkerWallet
from decimal import Decimal

class BookingCreateView(generics.CreateAPIView):
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        # Automatically set the customer as the logged-in user
        serializer.save(customer=self.request.user)


class BookingListView(generics.ListAPIView):
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        # Customers see their bookings, workers see assigned bookings
        if user.role == "customer":
            return Booking.objects.filter(customer=user)
        elif user.role == "worker":
            return Booking.objects.filter(worker=user)
        else:  # admin
            return Booking.objects.all()



class WorkerAcceptBookingView(generics.UpdateAPIView):
    queryset = Booking.objects.all()
    permission_classes = [permissions.IsAuthenticated]

    def update(self, request, *args, **kwargs):
        booking = self.get_object()

        if request.user.role != "worker":
            return Response({"detail": "Only workers can accept bookings"}, status=403)

        if booking.status != "pending":
            return Response({"detail": "Booking already processed"}, status=400)

        booking.worker = request.user
        booking.status = "accepted"
        booking.save()

        return Response({"detail": "Booking accepted"})
    



COMMISSION_RATE = Decimal("0.15")  # 15%

class WorkerCompleteBookingView(generics.UpdateAPIView):
    queryset = Booking.objects.all()
    permission_classes = [permissions.IsAuthenticated]

    def update(self, request, *args, **kwargs):
        booking = self.get_object()

        if request.user.role != "worker":
            return Response({"detail": "Only workers can complete bookings"}, status=403)

        if booking.worker != request.user:
            return Response({"detail": "Not your booking"}, status=403)

        if booking.status != "accepted":
            return Response({"detail": "Booking not accepted yet"}, status=400)

        # Calculate earnings
        commission = booking.price * COMMISSION_RATE
        worker_earning = booking.price - commission

        wallet, _ = WorkerWallet.objects.get_or_create(worker=request.user)
        wallet.balance += worker_earning
        wallet.save()

        booking.status = "completed"
        booking.save()

        return Response({
            "detail": "Booking completed",
            "earned": worker_earning,
            "commission": commission
        })