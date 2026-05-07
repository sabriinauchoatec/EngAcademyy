from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('cursos/', views.courses, name='courses'),
    path('todas-aulas/', views.all_courses, name='all_courses'),
    path('ranking/', views.ranking, name='ranking'),
    path('professores/', views.professors, name='professors'),
    path('aulas/', views.lessons, name='lessons'),
    path('ferramentas/', views.tools, name='tools'),
]