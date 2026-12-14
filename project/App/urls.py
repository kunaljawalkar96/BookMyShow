from django.contrib import admin
from django.urls import path
from App import views

urlpatterns=[
    path('',views.movies,name='home'),
    path('login',views.login_user,name="login"),
    path('logout',views.logout_user,name='logout'),
    path('rigister',views.register,name='register'),
    path('movie_detail/<int:id>',views.movies_detail,name='movie_detail'),
    path('book_movies/<int:id>/',views.book_movies,name='book_movies'),
    path('cart/',views.book_movies_view,name='cart'),
    path('remove_booking/<int:booking_id>/',views.remove_booking,name='remove_booking'),
]

