from django.shortcuts import render

# Create your views here.

def alunos_lista(request):
    return render(request, 'alunos/lista.html')

def alunos_novo(request):
    return render(request, 'alunos/novo.html')

def alunos_detalhe(request):
    return render(request, 'alunos/detalhe.html')