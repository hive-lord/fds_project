from django.core.validators import MaxValueValidator, MinValueValidator, RegexValidator
from django.db import models


class StudentRecord(models.Model):
    student_id = models.CharField(max_length=20, unique=True, validators=[RegexValidator(r'^[A-Za-z0-9_-]+$', 'Use letters, numbers, hyphens or underscores only.')])
    name = models.CharField(max_length=100)
    subject = models.CharField(max_length=60)
    study_hours = models.FloatField(validators=[MinValueValidator(0), MaxValueValidator(168)])
    score = models.FloatField(validators=[MinValueValidator(0), MaxValueValidator(100)])
    recorded_on = models.DateField()

    class Meta:
        ordering = ['student_id']

    def __str__(self):
        return f'{self.student_id} — {self.name}'
