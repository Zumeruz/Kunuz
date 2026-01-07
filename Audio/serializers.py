from rest_framework import serializers

from Audio.models import Asosiy, Boshqalar


class AudioAsosiySerializer(serializers.ModelSerializer):
    class Meta:
        model=Asosiy
        fields='__all__'

class AudioBoshqalarSerializer(serializers.ModelSerializer):
    class Meta:
        model=Boshqalar
        fields='__all__'