from django.http import FileResponse
from django.shortcuts import get_object_or_404
from drf_yasg.utils import swagger_auto_schema
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from apps.presupuestos.services.pdf_crear import crear_pdf
from apps.presupuestos.models.presupuesto import Presupuesto
from rest_framework.permissions import IsAuthenticated
from apps.presupuestos.api.serializers.presupuesto_serializer import PresupuestoSerializer


class CrearPDFAPIView(APIView):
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
            filename=f"{presupuesto.nombre}_{presupuesto.id}.pdf",
            content_type="application/pdf"
        )