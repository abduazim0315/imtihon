from django.db import models


class Uy(models.Model):
    nomi = models.CharField(max_length=100)
    manzil = models.CharField(max_length=100)
    xonalar_soni = models.PositiveIntegerField()
    maydoni = models.PositiveIntegerField()
    narxi = models.DecimalField(max_digits=10, decimal_places=0)
    tavsif = models.TextField()

    def __str__(self):
        return self.nomi
# Create your models here.
