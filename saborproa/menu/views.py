from django.shortcuts import render

def inicio(request):
    return render(request, 'menu/inicio.html')

def desayunos(request):
    return render(request, 'menu/desayunos.html')

def almuerzo(request):
    return render(request, 'menu/almuerzo.html')

def cena(request):
    return render(request, 'menu/cena.html')
