from rest_framework.serializers import ModelSerializer
from apps.presupuestos.models.trabajos import Trabajo
from apps.presupuestos.api.serializers.mano_obra_serializer import ManoObraSerializer
from apps.presupuestos.api.serializers.materiales_serializer import MaterialesSerializer
from apps.presupuestos.models.materiales import Materiales
from apps.presupuestos.models.mano_de_obra import ManoDeObra

class TrabajoSerializer(ModelSerializer):
    materiales = MaterialesSerializer(many=True)
    mano_de_obra = ManoObraSerializer(many=True)
    class Meta:
        model = Trabajo
        fields = ['name', 'total', 'materiales', 'mano_de_obra']

    # Metodo "create()" para crear los modelos relacionados correctamente.
    # El metodo "create()" sobreescribe al metodo por defecto que tiene los serializers, esto debe hacer cuando hay -
    # modelos relacionados entre si.
    # El metodo "create()" se ejecuta cuando se hace un datos.save() en un metodo POST.
    def create(self, validated_data):
        materiales_data = validated_data.pop("materiales")
        mano_de_obra_data = validated_data.pop("mano_de_obra")

        trabajo = Trabajo.objects.create(**validated_data)

        for material in materiales_data:
            Materiales.objects.create(trabajo=trabajo, **material)

        for mano_obra in mano_de_obra_data:
            ManoDeObra.objects.create(trabajo=trabajo, **mano_obra)

        return trabajo
