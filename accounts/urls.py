from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('login/submit/', views.handle_login, name='handle_login'),
    path('register/submit/', views.handle_register, name='handle_register'),
    path('logout/', views.logout_view, name='logout'),
    path('home/', views.home_view, name='home'),
]