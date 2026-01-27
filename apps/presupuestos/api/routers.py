from django.urls import path
from apps.presupuestos.api.views.crud import PresupuestoAPIView
from apps.presupuestos.api.views.crear_pdf import CrearPDFAPIView

urlpatterns = [
    path('presupuesto', PresupuestoAPIView.as_view()),
    path('presupuesto/pdf/<int:pk>/', CrearPDFAPIView.as_view())
]
