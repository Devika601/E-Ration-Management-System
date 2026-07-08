from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('order/', views.place_order, name='place_order'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('stock/add/', views.add_stock, name='add_stock'),
    path('stock/edit/<int:id>/', views.edit_stock, name='edit_stock'),
    path('stock/delete/<int:id>/', views.delete_stock, name='delete_stock'),
    path('stocks/', views.stock_list, name='stock_list'),
    path('orders/', views.order_list, name='order_list'),
    path('approve/<int:id>/', views.approve_order, name='approve_order'),
    path('reject/<int:id>/', views.reject_order, name='reject_order'),
    path('receipt/<int:id>/', views.receipt, name='receipt'),
    path('profile/', views.profile, name='profile'),
    path('reports/', views.reports, name='reports'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('logout/', views.logout_user, name='logout'),

]