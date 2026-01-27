from drf_yasg.utils import swagger_auto_schema
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from apps.presupuestos.api.serializers.presupuesto_serializer import PresupuestoSerializer
from apps.presupuestos.models.presupuesto import Presupuesto
from rest_framework.permissions import IsAuthenticated

class PresupuestoAPIView(APIView):

    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(
        operation_description="Obtiene la lista completa de presupuestos",
        responses={
            200: PresupuestoSerializer(many=True),
            500: "Error interno del servidor"
        },
        tags=['Presupuestos']
    )
    def get(self, request):
        datos = PresupuestoSerializer(Presupuesto.objects.filter(user = request.user), many=True)
        return Response(status=status.HTTP_200_OK, data=datos.data)

    @swagger_auto_schema(
        operation_description="Crea un nuevo presupuesto",
        request_body=PresupuestoSerializer,
        responses={
            200: PresupuestoSerializer(),
            400: "Datos inválidos",
            500: "Error interno del servidor"
        },
        tags=['Presupuestos']
    )
    def post(self, request):
        datos = PresupuestoSerializer(data=request.data)
        datos.is_valid(raise_exception=True)
        datos.save(user=request.user)
        return Response(status=status.HTTP_200_OK, data=datos.data)