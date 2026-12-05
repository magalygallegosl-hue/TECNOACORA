
from django.urls import path
from . import views

urlpatterns = [
    # PAGINA DE INICIO
    path('', views.inicio, name='inicio'),

    # GESTION DE EQUIPOS
    path('equipos/', views.equipos, name='equipos'),
    path('equipos/eliminar/<int:id>/', views.eliminar_equipo, name='eliminar_equipo'),
    path('equipos/editar/<int:id>/', views.editar_equipo, name='editar_equipo'),

    # REGISTRO DE INCIDENCIAS
    path('incidencias/', views.incidencias, name='incidencias'),

    # GESTION DE MANTENIMIENTO
    path('mantenimiento/', views.mantenimiento, name='mantenimiento'),

    # REPORTES
    path('reportes/', views.reportes, name='reportes'),
]
