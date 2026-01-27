from rest_framework import serializers
from apps.presupuestos.models.materiales import Materiales

class MaterialesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Materiales
        fields = ["material", "cantidad", "precio", "unidad", "total"]