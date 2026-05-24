from django.urls import path
from . import views

app_name = 'professores'

urlpatterns = [

    path('', views.professores_lista, name='lista'),
    path('novo/', views.professores_novo, name='novo'),
    path('detalhe/', views.professores_detalhe, name='detalhe')



]