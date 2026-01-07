from django.shortcuts import render
from rest_framework.generics import ListAPIView

from Jahon.models import Asosiy, Boshqalar
from Jahon.serializers import AllAsosiySerializer, AllBoshqalarSerializer


class AsosiyListView(ListAPIView):
    queryset = Asosiy.objects.all()
    serializer_class = AllAsosiySerializer

class BoshqalarListView(ListAPIView):
    queryset = Boshqalar.objects.all()
    serializer_class = AllBoshqalarSerializer
