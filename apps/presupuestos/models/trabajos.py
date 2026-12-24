from django.db import models
from apps.presupuestos.models.presupuesto import Presupuesto

class Trabajo(models.Model):
    presupuesto = models.ForeignKey(Presupuesto, related_name="trabajos", on_delete= models.CASCADE)
    name = models.CharField()
    total = models.IntegerField()