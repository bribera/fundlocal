from django.shortcuts import render

# Create your views here.
# Dans core/views.py ou pages/views.py

def home(request):
    return render(request, 'home.html')