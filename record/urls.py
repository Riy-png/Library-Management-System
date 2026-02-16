from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('addbook/', views.addbook, name='addbook'),
    path('book_list/', views.viewbooks, name='book_list'),
    path('book/<int:pk>/', views.book_detail, name='book_detail'),
    path('edit/<int:pk>/', views.edit_book, name='edit_book'),
    path('delete/<int:pk>/', views.delete_book, name='delete_book'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('register/', views.user_register, name='register'),
]

