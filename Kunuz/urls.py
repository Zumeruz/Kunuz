"""
URL configuration for Kunuz project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from Kunuz import settings

schema_view = get_schema_view(
   openapi.Info(
      title="Kun.uz",
      default_version='v1',
      description="Kun.uz loyihasining backend API hujjatlariga swagger",
   ),
   public=True,
   permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('uzb/', include('Ozbekiston.urls')),
    path('all/', include('Jahon.urls')),
    path('iqts/', include('Iqtisodiyot.urls')),
    path('jmyat/', include('Jamiyat.urls')),
    path('sport/', include('Sport.urls')),
    path('texno/', include('Texnalogiya.urls')),
    path('audio/', include('Audio.urls')),
    path('api/users/', include('users.urls')),


    # Swagger yo'llari
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)