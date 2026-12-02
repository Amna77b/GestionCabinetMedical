from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, RegexValidator
from django.core.exceptions import ValidationError
from django.utils import timezone


def validate_past_date(value):
    if value >= timezone.localdate():
        raise ValidationError("La date de naissance doit être antérieure à aujourd'hui.")


phone_validator = RegexValidator(r"^\d{8}$", "Le numéro doit contenir exactement 8 chiffres.")
cin_validator = RegexValidator(r"^\d{8}$", "Le CIN doit être composé d'exactement 8 chiffres.")


class User(AbstractUser):
    pass


class Specialty(models.Model):
    name = models.CharField(max_length=50)

    class Meta:
        verbose_name = 'Specialty'
        verbose_name_plural = 'Specialties'
        ordering = ['name']

    def __str__(self):
        return self.name


class Doctor(User):
    license_number = models.CharField(
        max_length=6, unique=True, validators=[MinLengthValidator(6)]
    )
    phone = models.CharField(max_length=8, validators=[phone_validator])
    specialties = models.ManyToManyField(Specialty, related_name='doctors', blank=True)

    class Meta:
        verbose_name = 'Doctor'
        verbose_name_plural = 'Doctors'

    def __str__(self):
        return f"Dr {self.last_name} {self.first_name}".strip()


class Patient(User):
    national_id = models.CharField(
        max_length=8, unique=True, validators=[cin_validator]
    )
    phone = models.CharField(max_length=8, validators=[phone_validator])
    birth_date = models.DateField(validators=[validate_past_date])

    class Meta:
        verbose_name = 'Patient'
        verbose_name_plural = 'Patients'

    def __str__(self):
        return f"{self.last_name} {self.first_name}".strip()