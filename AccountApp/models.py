from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, RegexValidator
from django.core.exceptions import ValidationError
from django.utils import timezone

def validate_past_date(value):
    if value >= timezone.localdate():
        raise ValidationError("La date de naissance doit être antérieure à aujourd'hui.")


phone_validator = RegexValidator(r"^\d{8}$", "Le numéro doit contenir exactement 8 chiffres.")
class Speciality(models.Model):
   name = models.CharField(max_length=100)

class User(AbstractUser):
   pass

class Doctor(User):
   licence_number = models.CharField(max_length=6, unique=True, validators=[MinLengthValidator(6)])
   phone = models.CharField(max_length=8, validators=[phone_validator])
   specialties = models.ManyToManyField(Speciality, related_name="doctors", blank=True)

class Patient(User):
   national_id = models.CharField(max_length=8, unique=True, validators=[RegexValidator(r"^\d{8}$", "Le CIN doit contenir exactement 8 chiffres.")],)
   phone = models.CharField(max_length=8, validators=[phone_validator])
   birth_date = models.DateField(validators=[validate_past_date])