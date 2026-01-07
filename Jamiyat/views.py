from django.shortcuts import render
from rest_framework.generics import ListAPIView

from Jamiyat.models import Asosiy, Boshqalar
from Jamiyat.serializers import JmyatAsosiySerializer, JmyatBoshqalarSerializer


class AsosiyListView(ListAPIView):
    queryset = Asosiy.objects.all()
    serializer_class = JmyatAsosiySerializer

class BoshqalarListView(ListAPIView):
    queryset = Boshqalar.objects.all()
    serializer_class = JmyatBoshqalarSerializer
