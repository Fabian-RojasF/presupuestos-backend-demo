from rest_framework.serializers import ModelSerializer
from apps.presupuestos.models.sleep_model import SleepModel

class SleepSerializer(ModelSerializer):
    class Meta:
        model = SleepModel
        fields = ['data']