from django.db import models
from apps.presupuestos.models.presupuesto import Presupuesto

class ManoDeObra(models.Model):
    presupuesto = models.ForeignKey(Presupuesto, related_name= "mano_de_obra", on_delete= models.CASCADE)
    descripcion = models.TextField()
    precio = models.IntegerField()
    unidad = models.CharField()
    cantidad = models.FloatField()
    total = models.IntegerField()
