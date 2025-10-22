from django.db import models
from userdetails.models import UserProfile, User
from dashboard.models import Booking
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.


class CounsellorPayment(models.Model):
    counsellor = models.OneToOneField(UserProfile, on_delete=models.CASCADE, related_name='payment_settings')
    session_fee = models.DecimalField(max_digits=10, decimal_places=2, default=50.00)  # In INR
    session_duration = models.IntegerField(default=20)  # In minutes
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.counsellor.name} - ₹{self.session_fee} for {self.session_duration} minutes"

class Rating(models.Model):
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE, related_name='rating')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='ratings_given')
    counsellor = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='ratings_received')
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    comment = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        unique_together = ('booking', 'user', 'counsellor')

    def __str__(self):
        return f'Rating {self.rating} for {self.counsellor.name} by {self.user.phone_number}'