from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('analogs/', views.analogs, name='analogs'),
    path('find/', views.find_analog, name='find_analog'),
    path('login/', views.login_view, name='login'),
    path('favorites/', views.favorites, name='favorites'),
    path('add_to_favorites/<int:product_id>/', views.add_to_favorites, name='add_to_favorites'),
    path('remove_favorite/<int:product_id>/', views.remove_favorite, name='remove_favorite'),


]

from django.urls import path
from . import views
