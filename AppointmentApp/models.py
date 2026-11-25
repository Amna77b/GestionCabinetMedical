from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.db import models
from django.utils import timezone
# Create your models here.
class Appointment(models.Model):
    class Status(models.TextChoices):
        PENDING = "PENDING", "En attente" #pour base , pour utilisateur
        CONFIRMED = "CONFIRMED", "Confirmé"
        CANCELLED = "CANCELLED", "Annulé"

    reason = models.TextField()
    prescription = models.FileField(
        upload_to="prescriptions/",
        blank=True,
        validators=[FileExtensionValidator(allowed_extensions=["pdf"])],
    )
    status = models.CharField(
        max_length=10, choices=Status.choices, default=Status.PENDING
    )
    duration_minutes = models.PositiveIntegerField(default=30)
    appointment_date = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    doctor = models.ForeignKey(
        "AccountApp.Doctor", on_delete=models.CASCADE, null=True, blank=True, related_name="appointments"
    )
    patient = models.ForeignKey(
        "AccountApp.Patient", on_delete=models.CASCADE, null=True, blank=True, related_name="appointments"
    )