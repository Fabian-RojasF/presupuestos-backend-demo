from django.urls import path
from apps.presupuestos.api.views.presupuestos import PresupuestoAPIView
from apps.presupuestos.api.views.presupuestos import PresupuestoID
from apps.presupuestos.api.views.presupuestos import CrearPDF
from apps.presupuestos.api.views.presupuestos import EditarPDF
from apps.presupuestos.api.views.presupuestos import SleepView

urlpatterns = [
    path('presupuesto', PresupuestoAPIView.as_view()),
    path('presupuesto/<int:pk>/', PresupuestoID.as_view()),
    path('presupuesto/pdf/<int:pk>/', CrearPDF.as_view()),
    path('presupuesto/editar/<int:pk>', EditarPDF.as_view()),
    path('sleep/', SleepView.as_view())
]
