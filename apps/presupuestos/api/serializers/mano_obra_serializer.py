from rest_framework import serializers
from apps.presupuestos.models.mano_de_obra import ManoDeObra

class ManoObraSerializer(serializers.ModelSerializer):
    class Meta:
        model = ManoDeObra
        fields = ["descripcion", "precio", "unidad", "cantidad", "total"]
