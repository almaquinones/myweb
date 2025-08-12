from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('desayunos/', views.desayunos, name='desayunos'),
    path('almuerzos/', views.almuerzo, name='almuerzo'),
    path('cenas/', views.cena, name='cena'),
]
