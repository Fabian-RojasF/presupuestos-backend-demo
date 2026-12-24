from django.db import models
from apps.presupuestos.models.trabajos import Trabajo

class ManoDeObra(models.Model):
    trabajo = models.ForeignKey(Trabajo, related_name= "mano_de_obra", on_delete= models.CASCADE)
    descripcion = models.TextField()
    precio = models.IntegerField()
    unidad = models.CharField()
    cantidad = models.FloatField()
    total = models.IntegerField()
