from django.db import models
from apps.presupuestos.models.trabajos import Trabajo

class Materiales(models.Model):
    trabajo = models.ForeignKey( Trabajo, related_name= "materiales", on_delete= models.CASCADE)
    material = models.CharField()
    cantidad = models.FloatField()
    precio = models.IntegerField()
    total = models.IntegerField()