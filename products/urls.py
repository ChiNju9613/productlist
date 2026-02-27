from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from .views import product_list, download_pdf

urlpatterns = [
    path('signup/', views.signup, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='products/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    
    path('products/', product_list, name='product_list'),
    path('products/pdf/', download_pdf, name='download_pdf'),
]