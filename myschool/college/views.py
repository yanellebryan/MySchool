from django.shortcuts import render

def index(request):
    return render(request, 'college/index.html')
