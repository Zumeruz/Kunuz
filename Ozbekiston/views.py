from django.shortcuts import render
from rest_framework.generics import ListAPIView

from Ozbekiston.models import Asosiy, Boshqalar
from Ozbekiston.serializers import UzbAsosiySerializer, UzbBoshqalarSerializer


class AsosiyListView(ListAPIView):
    queryset = Asosiy.objects.all()
    serializer_class = UzbAsosiySerializer

class BoshqalarListView(ListAPIView):
    queryset = Boshqalar.objects.all()
    serializer_class = UzbBoshqalarSerializer