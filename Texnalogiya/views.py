from django.shortcuts import render
from rest_framework.generics import ListAPIView

from Texnalogiya.models import Asosiy, Boshqalar
from Texnalogiya.serializers import TexnoAsosiySerializer, TexnoBoshqalarSerializer


class AsosiyListView(ListAPIView):
    queryset = Asosiy.objects.all()
    serializer_class = TexnoAsosiySerializer

class BoshqalarListView(ListAPIView):
    queryset = Boshqalar.objects.all()
    serializer_class = TexnoBoshqalarSerializer
