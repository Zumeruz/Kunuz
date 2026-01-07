from rest_framework import serializers

from Jamiyat.models import Asosiy, Boshqalar


class JmyatAsosiySerializer(serializers.ModelSerializer):
    class Meta:
        model=Asosiy
        fields='__all__'

class JmyatBoshqalarSerializer(serializers.ModelSerializer):
    class Meta:
        model=Boshqalar
        fields='__all__'