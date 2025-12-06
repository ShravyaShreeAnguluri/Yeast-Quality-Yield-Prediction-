from django.db import models

# Create your models here.
from django.db import models

class User(models.Model):
    username = models.CharField(max_length=150, unique=True)
    password = models.CharField(max_length=128)

    def __str__(self):
        return self.username

class YeastPrediction(models.Model):
    oxygen_level = models.FloatField()
    microbial_contamination = models.FloatField()
    nutrient_level = models.FloatField()
    temperature = models.FloatField()
    ph = models.FloatField()
    stress_factor = models.FloatField()
    sugar_values = models.FloatField()
    prediction = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Prediction: {self.prediction} at {self.created_at}"

class MolassesYeastPrediction(models.Model):
    sugar = models.FloatField()
    water = models.FloatField()
    urea = models.FloatField()
    temperature = models.FloatField()
    ph_level = models.FloatField()
    time = models.FloatField()
    other_nutrients = models.FloatField()
    predicted_molasses = models.FloatField()
    predicted_yeast = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Molasses: {self.predicted_molasses}, Yeast: {self.predicted_yeast} at {self.created_at}"
