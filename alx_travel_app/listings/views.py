from django.shortcuts import render
from .serializers import ListingSerializer, BookingSerializer
from .models import Listing, Booking
from django.http import Http404
from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from rest_framework import status
import uuid
# Create your views here.

class BookingListCreateView(APIView):
    """
    Lists all Booking, or create a new Booking
    """
    def get(self, request, format=None):
        bookings = Booking.objects.all()
        serializer = BookingSerializer(bookings, many=True)
        return Response(serializer.data)
    
    def post(self, request, format=None):
        serializer = BookingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class BookingDetailView(APIView):
    """
    Retrieve, update or delete a snippet instance.
    """
    def get_object(self, booking_id):
        return get_object_or_404(Booking, booking_id=booking_id)
    
    def get(self, request, booking_id):
        booking = self.get_object(booking_id)
        serializer = BookingSerializer(booking)
        return Response(serializer.data)
    
    def put(self, request, booking_id):
        booking = self.get_object(booking_id)
        serializer = BookingSerializer(booking, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, booking_id):
        booking = self.get_object(booking_id)
        booking.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

# ---- LISTING VIEWS ----
class ListingListCreateView(APIView):
    def get(self, request):
        listings = Listing.objects.all()
        serializer = ListingSerializer(listings, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ListingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ListingDetailView(APIView):
    def get_object(self, listing_id):
        return get_object_or_404(Listing, listing_id=listing_id)

    def get(self, request, listing_id):
        listing = self.get_object(listing_id)
        serializer = ListingSerializer(listing)
        return Response(serializer.data)

    def put(self, request, listing_id):
        listing = self.get_object(listing_id)
        serializer = ListingSerializer(listing, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, listing_id):
        listing = self.get_object(listing_id)
        listing.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

