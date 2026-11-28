from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
 
urlpatterns = [
    path('', views.home, name='home'),
 
    path('register/', views.register, name='register'),
 
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='books/login.html'
        ),
        name='login'
    ),
 
    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),

    path('add/', views.add_book, name='add_book'),

    path('my-books/', views.my_books, name='my_books'),

    path('edit/<int:book_id>/', views.edit_book, name='edit_book'),

    path('delete/<int:book_id>/', views.delete_book, name='delete_book'),

    path('api/summary/', views.book_summary_api, name='book_summary_api'),
 
 
]