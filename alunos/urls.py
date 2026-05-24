from django.urls import path

from . import views

app_name = 'alunos'

urlpatterns = [

    path('', views.alunos_lista, name='lista'),
    path('novo/', views.alunos_novo, name='novo'),
    path('detalhe/', views.alunos_detalhe, name='detalhe')

]