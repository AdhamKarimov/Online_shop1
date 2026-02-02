from django.urls import path

from . import views

urlpatterns = [
    path('blank/', views.WishListView.as_view(), name='blank'),
    path('checkout/', views.CheckoutView.as_view(), name='checkout'),
    path('register/', views.RegisterView.as_view(), name='register'),
    path('verify/', views.VerifyView.as_view(), name='verify'),
    path('login/', views.LoginView.as_view(), name='login'),
    path('logout/', views.logout_out, name='logout'),

]

