from rest_framework import serializers

from apps.presupuestos.models.mano_de_obra import ManoDeObra
from apps.presupuestos.models.materiales import Materiales
from apps.presupuestos.models.presupuesto import Presupuesto
from apps.presupuestos.api.serializers.trabajo_serializer import TrabajoSerializer
from apps.presupuestos.models.trabajos import Trabajo


class PresupuestoSerializer(serializers.ModelSerializer):
    trabajos = TrabajoSerializer(many=True)
    class Meta:
        model = Presupuesto
        fields = "__all__"
        read_only_fields = ["user"]

    def create(self, validated_data):
        trabajos_data = validated_data.pop("trabajos")
        presupuesto = Presupuesto.objects.create(**validated_data)

        for t in trabajos_data:
            materiales_data = t.pop("materiales", [])
            mano_de_obra_data = t.pop("mano_de_obra", [])

            trabajo = Trabajo.objects.create(presupuesto=presupuesto, **t)

            for material in materiales_data:
                Materiales.objects.create(trabajo=trabajo, **material)

            for mano_obra in mano_de_obra_data:
                ManoDeObra.objects.create(trabajo=trabajo, **mano_obra)

        return presupuesto

    def update(self, instance, validated_data):

        trabajos_data = validated_data.pop("trabajos", None)

        for atributo, valor in validated_data.items():
            setattr(instance, atributo, valor)

        instance.save()

        if trabajos_data is None:
            return instance

        instance.trabajos.all().delete()

        for trabajo_data in trabajos_data:
            materiales_data = trabajo_data.pop("materiales", [])
            mano_de_obra_data = trabajo_data.pop("mano_de_obra", [])

            trabajo = Trabajo.objects.create(presupuesto=instance, **trabajo_data)

            for material in materiales_data:
                Materiales.objects.create(trabajo=trabajo, **material)
                    
            for mano_obra in mano_de_obra_data:
                ManoDeObra.objects.create(trabajo=trabajo, **mano_obra)   
        
        return instance