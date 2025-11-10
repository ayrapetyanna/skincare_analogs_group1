from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Product, Favorite  
from django.contrib.auth import authenticate, login

# главная страница
def home(request):
    return render(request, 'home.html')


# страница с формой для подбора аналогов
def analogs(request):
    return render(request, 'analogs.html')


# страница входа
def login_view(request):
    if request.method == 'POST':
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        return redirect('home')
    return render(request, 'login.html')


def find_analog(request):
    if request.method == 'POST':
        product_name = request.POST.get('product_name')

        
        product = Product.objects.filter(foreign_product__icontains=product_name).first()

        if product:
            return render(request, 'result.html', {'product': product})
        else:
            return render(request, 'result.html', {'error': 'Продукт не найден'})

    return render(request, 'analogs.html')


@login_required
def add_to_favorites(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    Favorite.objects.get_or_create(user=request.user, product=product)
    return redirect('favorites')


@login_required
def favorites(request):
    favorites_list = Favorite.objects.filter(user=request.user)
    return render(request, 'favorites.html', {'favorites': favorites_list})

@login_required
def remove_favorite(request, product_id):
    if request.method == 'POST':
        Favorite.objects.filter(user=request.user, product_id=product_id).delete()
    return redirect('favorites')


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('phone')  
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            next_url = request.GET.get('next', 'home')
            return redirect(next_url)
        else:
            return render(request, 'login.html', {'error': 'Неверные данные'})

    return render(request, 'login.html')

