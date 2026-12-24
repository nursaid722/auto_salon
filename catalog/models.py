from django.db import models


class Car(models.Model):
    model_name = models.CharField(max_length=150)
    specs = models.TextField(blank=True)
    dealer_email = models.EmailField(blank=True)
    official_site = models.URLField(blank=True)
    stock_delta = models.IntegerField(default=0)
    views = models.PositiveIntegerField(default=0)
    rating = models.FloatField(null=True, blank=True)
    price = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    listed_date = models.DateField(auto_now_add=True)
    test_drive_time = models.TimeField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    warranty_period = models.DurationField(null=True, blank=True)
    is_available = models.BooleanField(default=True)
    brochure = models.FileField(upload_to="cars/brochures/", blank=True)

    def __str__(self):
        return self.model_name