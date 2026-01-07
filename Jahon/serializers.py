from rest_framework import serializers

from Jahon.models import Asosiy, Boshqalar


class AllAsosiySerializer(serializers.ModelSerializer):
    class Meta:
        model=Asosiy
        fields='__all__'

class AllBoshqalarSerializer(serializers.ModelSerializer):
    class Meta:
        model=Boshqalar
        fields='__all__'