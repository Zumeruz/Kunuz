from rest_framework import serializers

from Texnalogiya.models import Asosiy, Boshqalar


class TexnoAsosiySerializer(serializers.ModelSerializer):
    class Meta:
        model=Asosiy
        fields='__all__'

class TexnoBoshqalarSerializer(serializers.ModelSerializer):
    class Meta:
        model=Boshqalar
        fields='__all__'