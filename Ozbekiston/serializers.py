from rest_framework import serializers

from Ozbekiston.models import Asosiy, Boshqalar


class UzbAsosiySerializer(serializers.ModelSerializer):
    class Meta:
        model=Asosiy
        fields='__all__'

class UzbBoshqalarSerializer(serializers.ModelSerializer):
    class Meta:
        model=Boshqalar
        fields='__all__'