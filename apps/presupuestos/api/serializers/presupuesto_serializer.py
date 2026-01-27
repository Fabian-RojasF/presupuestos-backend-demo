from rest_framework import serializers
from apps.presupuestos.api.serializers.mano_obra_serializer import ManoObraSerializer
from apps.presupuestos.api.serializers.materiales_serializer import MaterialesSerializer
from apps.presupuestos.models.presupuesto import Presupuesto
from apps.presupuestos.models.materiales import Materiales
from apps.presupuestos.models.mano_de_obra import ManoDeObra


class PresupuestoSerializer(serializers.ModelSerializer):
    materiales = MaterialesSerializer(many=True)
    mano_de_obra = ManoObraSerializer(many=True)

    class Meta:
        model = Presupuesto
        fields = "__all__"
        read_only_fields = ["user"]

    # Metodo "create()" para crear los modelos relacionados correctamente.
    # El metodo "create()" sobreescribe al metodo por defecto que tiene los serializers, esto debe hacer cuando hay -
    # modelos relacionados entre si.
    # El metodo "create()" se ejecuta cuando se hace un datos.save() en un metodo POST.
    def create(self, validated_data):
        materiales_data = validated_data.pop("materiales")
        mano_de_obra_data = validated_data.pop("mano_de_obra")

        presupuesto = Presupuesto.objects.create(**validated_data)

        for material in materiales_data:
            Materiales.objects.create(presupuesto = presupuesto, **material)

        for mano_obra in mano_de_obra_data:
            ManoDeObra.objects.create(presupuesto = presupuesto, **mano_obra)

        return presupuesto