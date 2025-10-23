from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Avg
from .models import Calificacion
from .forms import CalificacionForm

# Create your views here.

def listar_calificaciones(request):
    """Vista para listar todas las calificaciones"""
    calificaciones = Calificacion.objects.all()
    promedio_general = Calificacion.objects.all().aggregate(Avg('promedio'))['promedio__avg']
    
    context = {
        'calificaciones': calificaciones,
        'promedio_general': promedio_general if promedio_general else 0
    }
    return render(request, 'calificaciones/listar.html', context)

def crear_calificacion(request):
    """Vista para crear una nueva calificación"""
    if request.method == 'POST':
        form = CalificacionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Calificación creada exitosamente.')
            return redirect('listar_calificaciones')
    else:
        form = CalificacionForm()
    
    context = {
        'form': form,
        'titulo': 'Crear Nueva Calificación'
    }
    return render(request, 'calificaciones/crear.html', context)

def editar_calificacion(request, id):
    """Vista para editar una calificación existente"""
    calificacion = get_object_or_404(Calificacion, id=id)
    
    if request.method == 'POST':
        form = CalificacionForm(request.POST, instance=calificacion)
        if form.is_valid():
            form.save()
            messages.success(request, 'Calificación actualizada exitosamente.')
            return redirect('listar_calificaciones')
    else:
        form = CalificacionForm(instance=calificacion)
    
    context = {
        'form': form,
        'calificacion': calificacion,
        'titulo': 'Editar Calificación'
    }
    return render(request, 'calificaciones/editar.html', context)

def eliminar_calificacion(request, id):
    """Vista para eliminar una calificación"""
    calificacion = get_object_or_404(Calificacion, id=id)
    
    if request.method == 'POST':
        calificacion.delete()
        messages.success(request, 'Calificación eliminada exitosamente.')
        return redirect('listar_calificaciones')
    
    context = {
        'calificacion': calificacion
    }
    return render(request, 'calificaciones/eliminar.html', context)

def promedio_general(request):
    """Vista para mostrar el promedio general de todas las calificaciones"""
    promedio_general = Calificacion.objects.all().aggregate(Avg('promedio'))['promedio__avg']
    total_estudiantes = Calificacion.objects.count()
    
    context = {
        'promedio_general': promedio_general if promedio_general else 0,
        'total_estudiantes': total_estudiantes
    }
    return render(request, 'calificaciones/promedio_general.html', context)
