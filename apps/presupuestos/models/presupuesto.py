from django.db import models
from django.conf import settings

class Presupuesto(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,related_name="presupuestos",on_delete= models.CASCADE)
    nombre = models.CharField(default="presupuesto")
    pdf_id = models.CharField()
    fecha_emision = models.DateTimeField()
    nombre_cliente = models.CharField()
    direccion_cliente = models.TextField(default=" ")
    telefono_cliente = models.TextField(default=" ")
    consideraciones = models.TextField(default=" ")
    sub_total = models.IntegerField()
    iva = models.IntegerField()
    total = models.IntegerField()