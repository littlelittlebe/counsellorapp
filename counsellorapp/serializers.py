from rest_framework import serializers
from dashboard.models import Booking
from .models import CounsellorPayment, Rating

class UpcomingSessionSerializer(serializers.ModelSerializer):
    user_name = serializers.SerializerMethodField()
    booking_id = serializers.IntegerField(source='id')
    scheduled_time = serializers.DateTimeField(source='scheduled_at')

    class Meta:
        model = Booking
        fields = ['booking_id', 'user_name', 'scheduled_time', 'session_duration']

    def get_user_name(self, obj):
        if obj.user and hasattr(obj.user, 'user'):
            return obj.user.user.get_full_name() or obj.user.user.username
        return "Anonymous"

class RecentActivitySerializer(serializers.Serializer):
    activity_id = serializers.IntegerField()
    type = serializers.CharField()
    description = serializers.CharField()
    timestamp = serializers.DateTimeField()

class CounsellorPaymentSerializer(serializers.ModelSerializer):
    user_id = serializers.IntegerField(source='counsellor.user.id', read_only=True)
    counsellor_name = serializers.CharField(source='counsellor.name', read_only=True)

    class Meta:
        model = CounsellorPayment
        fields = ['user_id', 'counsellor_name', 'session_fee', 'session_duration', 'updated_at']
        read_only_fields = ['user_id','updated_at', 'counsellor_name']

    def update(self, instance, validated_data):
        instance.session_fee = validated_data.get('session_fee', instance.session_fee)
        instance.session_duration = validated_data.get('session_duration', instance.session_duration)
        instance.save()
        return instance

class RatingSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField()
    counsellor = serializers.StringRelatedField()

    class Meta:
        model = Rating
        fields = ['id', 'booking', 'user', 'counsellor', 'rating', 'comment', 'created_at']
        read_only_fields = ['user', 'counsellor', 'created_at']

    def validate(self, data):
        """
        Check that the user making the request is the one associated with the booking.
        """
        booking = data.get('booking')
        request = self.context.get('request')
        
        if not request or not hasattr(request, 'user'):
            raise serializers.ValidationError("Request context is missing.")

        if booking.user != request.user:
            raise serializers.ValidationError("You can only rate bookings that you have made.")
            
        if booking.status != 'completed':
            raise serializers.ValidationError("You can only rate completed bookings.")
            
        if Rating.objects.filter(booking=booking).exists():
            raise serializers.ValidationError("This booking has already been rated.")

        return data
