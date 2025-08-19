from django.urls import path
from .views import (
    ListingListCreateView,
    ListingDetailView,
    BookingListCreateView,
    BookingDetailView,
)

urlpatterns = [
    # ---- LISTINGS ----
    path("listings/", ListingListCreateView.as_view(), name="listing-list-create"),
    path("listings/<uuid:listing_id>/", ListingDetailView.as_view(), name="listing-detail"),

    # ---- BOOKINGS ----
    path("bookings/", BookingListCreateView.as_view(), name="booking-list-create"),
    path("bookings/<uuid:booking_id>/", BookingDetailView.as_view(), name="booking-detail"),
]
