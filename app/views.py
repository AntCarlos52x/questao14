from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime

# Create your views here.

def agenda(request, data):
    try:
        data_formatada = datetime.strptime(data, '%Y-%m-%d')
        return HttpResponse(f"Data válida: {data_formatada.strftime('%d/%m/%Y')}")
    except ValueError:
        return HttpResponse("Data inválida! Use o formato YYYY-MM-DD.")
