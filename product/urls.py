from django.urls import path
from . import views

urlpatterns = [
    path('index/', views.HomeView.as_view(), name='home'),
    path('store/', views.StoreView.as_view(), name='store'),
    path('product/<int:id>/', views.ProductView.as_view(), name='product'),
]