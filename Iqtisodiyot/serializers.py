from rest_framework import serializers

from Iqtisodiyot.models import Asosiy, Boshqalar


class IqtsAsosiySerializer(serializers.ModelSerializer):
    class Meta:
        model=Asosiy
        fields='__all__'

class IqtsBoshqalarSerializer(serializers.ModelSerializer):
    class Meta:
        model=Boshqalar
        fields='__all__'