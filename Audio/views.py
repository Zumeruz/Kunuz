from django.shortcuts import render
from rest_framework.generics import ListAPIView

from Audio.models import Asosiy, Boshqalar
from Audio.serializers import AudioAsosiySerializer, AudioBoshqalarSerializer


class AsosiyListView(ListAPIView):
    queryset = Asosiy.objects.all()
    serializer_class = AudioAsosiySerializer

class BoshqalarListView(ListAPIView):
    queryset = Boshqalar.objects.all()
    serializer_class = AudioBoshqalarSerializer
