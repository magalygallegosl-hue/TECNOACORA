
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views


urlpatterns = [

    # ADMINISTRADOR
    path('admin/', admin.site.urls),

    # INICIO DE SESION
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='principal/login.html'
        ),
        name='login'
    ),

    # CERRAR SESION
    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),

    # API REST
    path(
        'api/',
        include('principal.api_urls')
    ),

    # SISTEMA PRINCIPAL
    path(
        '',
        include('principal.urls')
    ),

]
