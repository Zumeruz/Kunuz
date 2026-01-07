from django.urls import path

from Iqtisodiyot.views import AsosiyListView, BoshqalarListView

urlpatterns=[
    path('asosiylist/', AsosiyListView.as_view(), name="asosiy_list"),
    path('boshqalarlist/<int:pk>/', BoshqalarListView.as_view(), name="boshqalar_list")
]