from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate, logout as auth_logout
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import CustomUserCreationForm, ProfileForm
from .models import CustomUser
from django.shortcuts import get_object_or_404

# Create your views here.
def register(request):
    if request.method == 'POST':
        # Handle form submission
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Inscription réussi ! Bienvenue {user.username}! sur FundLocal.')
            return redirect('home')  # Redirect to home page after successful registration
    else:
        form = CustomUserCreationForm()
    return render(request, 'users/register.html', {"form" : form})

def login_view(request):
    # Si l'utilisateur est déjà connecté, rediriger
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = AuthenticationForm(request, data =request.POST)
        if form.is_valid():  # Validation importante !
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Connexion réussie ! Bienvenue {user.username}!')
            return redirect('home')
        else:
            messages.error(request, 'Nom d\'utilisateur ou mot de passe invalide.')
    else:
        form = AuthenticationForm()
    
    return render(request, 'users/login.html', {"form" : form})

@login_required
def profile(request, username):
    user = get_object_or_404(CustomUser, username=username)
    context = {
        'profile_user': user
    }
    return render(request, 'users/profile.html', context)

@login_required
def profile_edit(request):
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance = request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profil mis à jour avec succès.')
            return redirect('profile', username=request.user.username)
    else:
        form = ProfileForm(instance=request.user)
    return render(request, 'users/profile_edit.html', {'form': form})

@login_required
def logout_view(request):
    auth_logout(request)
    return redirect('login') 