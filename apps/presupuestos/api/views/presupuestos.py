from drf_yasg.utils import swagger_auto_schema
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from apps.presupuestos.api.serializers.presupuesto_serializer import PresupuestoSerializer
from apps.presupuestos.models.presupuesto import Presupuesto
from rest_framework.permissions import IsAuthenticated
from django.http import FileResponse
from django.shortcuts import get_object_or_404
from django import http
from apps.presupuestos.services.pdf_crear import crear_pdf
from apps.presupuestos.models.sleep_model import SleepModel
from apps.presupuestos.api.serializers.sleep_serializer import SleepSerializer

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

class PresupuestoID(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk, user):
        return get_object_or_404(Presupuesto, pk=pk, user=user)

    @swagger_auto_schema(
            operation_description="Obtiene un presupuesto por ID",
            responses={
                200: PresupuestoSerializer(),
                500: "Error interno del servidor"
            },
            tags=['Presupuestos']
        )
    def get(self, request, pk):

        presupuesto = self.get_object(pk, request.user)
        serializer = PresupuestoSerializer(presupuesto)
        return Response(serializer.data, status= status.HTTP_200_OK)

class EditarPDF(APIView):

    permission_classes = [IsAuthenticated]

    def get_object(self, pk, user):
        return get_object_or_404(Presupuesto, pk=pk, user=user)

    def put(self, request, pk, format=None):
        presupuesto = self.get_object(pk, request.user)
        serializer = PresupuestoSerializer(presupuesto, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CrearPDF(APIView):
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(
        operation_description="Obtiene la lista completa de presupuestos",
        responses={
            500: "Error interno del servidor"
        },
        tags=['Presupuestos']
    )
    def get(self,request, pk):
        presupuesto = get_object_or_404(Presupuesto,pk=pk, user=request.user)
        pdf = crear_pdf(presupuesto)

        return FileResponse(
            pdf,
            as_attachment=True,
            filename=f"{presupuesto.nombre}_{presupuesto.pk}.pdf",
            content_type="application/pdf"
        )

class SleepView(APIView):
        def get(self, request):
            datos = SleepSerializer(SleepModel.objects.all(), many=True)
            return Response(status=status.HTTP_200_OK, data=datos.data)

    
