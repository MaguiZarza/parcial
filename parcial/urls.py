from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', lambda request: redirect('login')),  # <-- esto redirige la raíz
    path('', include('usuarios.urls')),
    path('', include('alumnos.urls')),
]
