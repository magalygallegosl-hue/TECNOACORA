

from django.db import models


# MODELO DE INCIDENCIAS
class Incidencia(models.Model):

    TIPOS_INCIDENCIA = [
        ('Hardware', 'Problema de hardware'),
        ('Software', 'Problema de software'),
        ('Internet', 'Problema de internet'),
        ('Sistema operativo', 'Falla del sistema operativo'),
        ('Otro', 'Otro'),
    ]

    ESTADOS = [
        ('Pendiente', 'Pendiente'),
        ('En proceso', 'En proceso'),
        ('Solucionado', 'Solucionado'),
    ]

    codigo_equipo = models.CharField(max_length=50)
    nombre_equipo = models.CharField(max_length=100)
    tipo = models.CharField(max_length=30, choices=TIPOS_INCIDENCIA)
    fecha = models.DateField()
    descripcion = models.TextField()
    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default='Pendiente'
    )

    def __str__(self):
        return f"{self.codigo_equipo} - {self.nombre_equipo}"


# MODELO DE EQUIPOS
class Equipo(models.Model):

    ESTADOS = [
        ('Operativo', 'Operativo'),
        ('En mantenimiento', 'En mantenimiento'),
        ('Inoperativo', 'Inoperativo'),
    ]

    codigo = models.CharField(max_length=50, unique=True)
    nombre = models.CharField(max_length=100)
    marca = models.CharField(max_length=100)
    modelo = models.CharField(max_length=100)
    numero_serie = models.CharField(max_length=100)
    ubicacion = models.CharField(max_length=100)
    estado = models.CharField(
        max_length=30,
        choices=ESTADOS,
        default='Operativo'
    )

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"


# MODELO DE MANTENIMIENTO
class Mantenimiento(models.Model):

    TIPOS = [
        ('Preventivo', 'Preventivo'),
        ('Correctivo', 'Correctivo'),
    ]

    ESTADOS = [
        ('Pendiente', 'Pendiente'),
        ('En proceso', 'En proceso'),
        ('Finalizado', 'Finalizado'),
    ]

    codigo_equipo = models.CharField(max_length=50)
    nombre_equipo = models.CharField(max_length=100)
    tipo = models.CharField(max_length=20, choices=TIPOS)
    fecha = models.DateField()
    descripcion = models.TextField()
    tecnico = models.CharField(max_length=100)
    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default='Pendiente'
    )

    def __str__(self):
        return f"{self.codigo_equipo} - {self.nombre_equipo}"
