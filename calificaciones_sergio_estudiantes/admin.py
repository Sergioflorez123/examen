from django.contrib import admin
from .models import Calificacion

# Register your models here.

@admin.register(Calificacion)
class CalificacionAdmin(admin.ModelAdmin):
    list_display = ['nombre_estudiante', 'identificacion', 'asignatura', 'nota1', 'nota2', 'nota3', 'promedio']
    list_filter = ['asignatura']
    search_fields = ['nombre_estudiante', 'identificacion', 'asignatura']
    readonly_fields = ['promedio']
    ordering = ['nombre_estudiante']
