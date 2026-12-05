
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Incidencia, Equipo, Mantenimiento


# PAGINA DE INICIO
@login_required
def inicio(request):

    total_equipos = Equipo.objects.count()

    equipos_operativos = Equipo.objects.filter(
        estado='Operativo'
    ).count()

    equipos_mantenimiento = Equipo.objects.filter(
        estado='En mantenimiento'
    ).count()

    total_incidencias = Incidencia.objects.count()

    return render(request, 'principal/inicio.html', {
        'total_equipos': total_equipos,
        'equipos_operativos': equipos_operativos,
        'equipos_mantenimiento': equipos_mantenimiento,
        'total_incidencias': total_incidencias,
    })


# GESTION DE EQUIPOS
@login_required
def equipos(request):

    if request.method == 'POST':
        Equipo.objects.create(
            codigo=request.POST.get('codigo'),
            nombre=request.POST.get('nombre'),
            marca=request.POST.get('marca'),
            modelo=request.POST.get('modelo'),
            numero_serie=request.POST.get('numero_serie'),
            ubicacion=request.POST.get('ubicacion'),
            estado=request.POST.get('estado')
        )

        return redirect('equipos')

    registros = Equipo.objects.all().order_by('-id')

    return render(request, 'principal/equipos.html', {
        'registros': registros
    })


# ELIMINAR EQUIPO
@login_required
def eliminar_equipo(request, id):

    if request.method == 'POST':
        equipo = get_object_or_404(Equipo, id=id)
        equipo.delete()

    return redirect('equipos')


# EDITAR EQUIPO
@login_required
def editar_equipo(request, id):

    equipo = get_object_or_404(Equipo, id=id)

    if request.method == 'POST':

        equipo.codigo = request.POST.get('codigo')
        equipo.nombre = request.POST.get('nombre')
        equipo.marca = request.POST.get('marca')
        equipo.modelo = request.POST.get('modelo')
        equipo.numero_serie = request.POST.get('numero_serie')
        equipo.ubicacion = request.POST.get('ubicacion')
        equipo.estado = request.POST.get('estado')

        equipo.save()

        return redirect('equipos')

    return render(request, 'principal/editar_equipo.html', {
        'equipo': equipo
    })


# REGISTRO DE INCIDENCIAS
@login_required
def incidencias(request):

    if request.method == 'POST':
        Incidencia.objects.create(
            codigo_equipo=request.POST.get('codigo_equipo'),
            nombre_equipo=request.POST.get('nombre_equipo'),
            tipo=request.POST.get('tipo'),
            fecha=request.POST.get('fecha'),
            descripcion=request.POST.get('descripcion'),
            estado=request.POST.get('estado')
        )

        return redirect('incidencias')

    registros = Incidencia.objects.all().order_by('-id')

    return render(request, 'principal/incidencias.html', {
        'registros': registros
    })


# GESTION DE MANTENIMIENTO
@login_required
def mantenimiento(request):

    if request.method == 'POST':
        Mantenimiento.objects.create(
            codigo_equipo=request.POST.get('codigo_equipo'),
            nombre_equipo=request.POST.get('nombre_equipo'),
            tipo=request.POST.get('tipo'),
            fecha=request.POST.get('fecha'),
            descripcion=request.POST.get('descripcion'),
            tecnico=request.POST.get('tecnico'),
            estado=request.POST.get('estado')
        )

        return redirect('mantenimiento')

    registros = Mantenimiento.objects.all().order_by('-id')

    return render(request, 'principal/mantenimiento.html', {
        'registros': registros
    })


# REPORTES DEL SISTEMA
@login_required
def reportes(request):

    total_equipos = Equipo.objects.count()

    total_incidencias = Incidencia.objects.count()

    incidencias_pendientes = Incidencia.objects.filter(
        estado='Pendiente'
    ).count()

    total_mantenimientos = Mantenimiento.objects.count()

    mantenimientos_finalizados = Mantenimiento.objects.filter(
        estado='Finalizado'
    ).count()

    return render(request, 'principal/reportes.html', {
        'total_equipos': total_equipos,
        'total_incidencias': total_incidencias,
        'incidencias_pendientes': incidencias_pendientes,
        'total_mantenimientos': total_mantenimientos,
        'mantenimientos_finalizados': mantenimientos_finalizados,
    })
