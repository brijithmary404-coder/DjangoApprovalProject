from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('register/', views.registerpage, name='register'),
    path('adminpage/', views.adminpage, name='adminpage'),
    path('approve/<int:id>/', views.approve_user, name='approve'),
    path('reject/<int:id>/', views.reject_user, name='reject'),

]