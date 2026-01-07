from rest_framework import serializers

from Sport.models import Asosiy, Boshqalar


class SportAsosiySerializer(serializers.ModelSerializer):
    class Meta:
        model=Asosiy
        fields='__all__'

class SportBoshqalarSerializer(serializers.ModelSerializer):
    class Meta:
        model=Boshqalar
        fields='__all__'