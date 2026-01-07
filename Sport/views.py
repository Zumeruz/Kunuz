from django.shortcuts import render
from rest_framework.generics import ListAPIView

from Sport.models import Asosiy, Boshqalar
from Sport.serializers import SportAsosiySerializer, SportBoshqalarSerializer


class AsosiyListView(ListAPIView):
    queryset = Asosiy.objects.all()
    serializer_class = SportAsosiySerializer

class BoshqalarListView(ListAPIView):
    queryset = Boshqalar.objects.all()
    serializer_class = SportBoshqalarSerializer
