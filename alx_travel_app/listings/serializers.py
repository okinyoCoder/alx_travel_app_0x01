from rest_framework import serializers
from .models import Listing, Booking
from datetime import timedelta

class ListingSerializer(serializers.ModelSerializer):
    class meta:
        model = Listing
        fields = '__all__'


class BookingSerializer(serializers.ModelSerializer):
    class meta:
        model = Booking
        fields = '__all__'
        read_only_fields = ["total_price", "booking_id", "created_at"]

    def validate(self, data):
        """Validate dates and compute total price."""
        start_date = data.get('start_date')
        end_date = data.get('end_date')
        listing = data.get('listing')

        if start_date and end_date:
            num_nights = (end_date - start_date).days
            if num_nights <= 0:
                raise serializers.ValidationError(
                    {"end_date": "End date must be after start date."}
                )
            if listing:
                data['total_price'] = num_nights * listing.pricepernight

    def create(self, validated_data):
        return Booking.objects.create(**validated_data)
    
    def update(self, instance, validated_data):
        """Recalculate price on update if dates changes"""
        instance.start_date = validated_data.get("start_date", instance.start_date)
        instance.end_date = validated_data.get("end_date", instance.end_date)
        instance.status = validated_data.get("status", instance.status)
        instance.listing = validated_data.get("listing", instance.listing)

        num_nights = (instance.end_date - instance.start_date).days
        if num_nights > 0:
            instance.total_price = num_nights * instance.listing.price_per_night
        
        instance.save()
        return instance