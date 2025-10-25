from django.shortcuts import redirect, render
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from dashboard.models import Category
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


# categories page view 
@login_required(login_url='login')
def categories(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        image = request.FILES.get('image')
        description = request.POST.get('description')
        slug = request.POST.get('slug')

        # Check if slug already exists
        if Category.objects.filter(slug=slug).exists():
            messages.error(request, "Category with this slug already exists!")
        else: 
            category = Category(
                name=name,
                image=image,
                description=description,
                slug=slug
            )
            category.save()
            messages.success(request, "Category created successfully!")

        
    categories = Category.objects.all()
    return render(request, 'dashboard/categories.html', {
        'categories': categories
    })


# edit categories by id
@login_required(login_url='login')
def editCategory(request):
    if request.method == 'POST':
        category_id = request.POST.get('category_id')
        name = request.POST.get('name')
        image = request.FILES.get('image')
        description = request.POST.get('description')
        slug = request.POST.get('slug')

        category = Category.objects.get(id=category_id)
        category.name = name
        if image:
            category.image = image
        category.description = description
        category.slug = slug
        category.save()
        messages.success(request, "Category updated successfully!")
    return redirect('/dashboard/categories')

# delete categories by id 
@login_required(login_url='login')
def deleteCategory(request, id):
    category = Category.objects.get(id=id)
    category.delete()
    messages.success(request, "Category deleted successfully!")
    return redirect('/dashboard/categories')