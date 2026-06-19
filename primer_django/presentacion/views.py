from django.shortcuts import render

def inicio(request):
    return render(request, 'presentacion/inicio.html')