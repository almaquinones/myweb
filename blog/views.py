from django.shortcuts import render

def blog_home(request):
    posts = [
        {'id': 1, 'titulo': 'Las nuevas voces de la literatura'},
        {'id': 2, 'titulo': 'Premios literarios del mes'},
        {'id': 3, 'titulo': 'Autores emergentes que debes conocer'},
        {'id': 4, 'titulo': 'Eventos literarios imperdibles'},
        {'id': 5, 'titulo': 'Tendencias en géneros narrativos'},
    ]
    return render(request, 'blog/home.html', {'posts': posts})

def blog_recomendaciones(request):
    libros = [
        {'titulo': 'Cien Años de Soledad', 'autor': 'Gabriel García Márquez'},
        {'titulo': 'Rayuela', 'autor': 'Julio Cortázar'},
        {'titulo': 'Pedro Páramo', 'autor': 'Juan Rulfo'},
    ]
    return render(request, 'blog/recomendaciones.html', {'libros': libros})

def autores_destacados(request):
    autores = [
        {'nombre': 'Isabel Allende', 'pais': 'Chile', 'obra': 'La casa de los espíritus'},
        {'nombre': 'Mario Vargas Llosa', 'pais': 'Perú', 'obra': 'La ciudad y los perros'},
        {'nombre': 'Jorge Luis Borges', 'pais': 'Argentina', 'obra': 'Ficciones'},
    ]
    return render(request, 'blog/autores.html', {'autores': autores})