from django.db import models
from apps.presupuestos.models.presupuesto import Presupuesto

class Materiales(models.Model):
    presupuesto = models.ForeignKey( Presupuesto, related_name= "materiales", on_delete= models.CASCADE)
    material = models.CharField()
    cantidad = models.FloatField()
    unidad = models.CharField()
    precio = models.IntegerField()
    total = models.IntegerField()