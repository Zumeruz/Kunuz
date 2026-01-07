from django.shortcuts import render
from rest_framework.generics import ListAPIView

from Iqtisodiyot.models import Asosiy, Boshqalar
from Iqtisodiyot.serializers import IqtsAsosiySerializer, IqtsBoshqalarSerializer


class AsosiyListView(ListAPIView):
    queryset = Asosiy.objects.all()
    serializer_class = IqtsAsosiySerializer

class BoshqalarListView(ListAPIView):
    queryset = Boshqalar.objects.all()
    serializer_class = IqtsBoshqalarSerializer
