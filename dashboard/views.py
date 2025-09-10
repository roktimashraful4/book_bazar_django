from django.shortcuts import redirect, render
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
# Create your views here.
@login_required(login_url='login') 
def home(request):
    return render(request, 'dashboard/home.html')


def loginView(request):
    if request.user.is_authenticated:
        return redirect('/dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        # Authenticate user
        from django.contrib.auth import authenticate, login
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('/dashboard')
        else:
            messages.error(request, 'Invalid credentials')
            return redirect('login')
    return render(request, 'dashboard/login.html')


# logout view
def logoutView(request):
    from django.contrib.auth import logout
    logout(request)
    return redirect('/login')