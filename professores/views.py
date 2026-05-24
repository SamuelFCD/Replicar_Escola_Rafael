from django.shortcuts import render

# Create your views here.

def professores_lista(request):
    return render(request, 'professores/lista.html')

def professores_novo(request):
    return render(request, 'professores/novo.html')

def professores_detalhe(request):
    return render(request, 'professores/detalhe.html')