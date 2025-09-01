from django.db import models
class Servicio(models.Model):
    nombre = models.CharField(max_length = 80 )
    descripcion = models.TextField(blank = True , null = True)
    precio = models.DecimalField(max_digits=12 , decimal_places=2)

    def __str__(self):
        return self.nombre


# Create your models here.
