from django.urls import path
from . import views

urlpatterns = [
    # API endpoints
    path('api/movies/', views.MovieList.as_view(), name='api_movies'),
    path('api/reviews/', views.ReviewList.as_view(), name='api_reviews'),
    path('api/bookings/', views.BookingList.as_view(), name='api_bookings'),
    
    # Template views
    path('', views.home, name='home'),
    path('movies/', views.movie_list, name='movie_list'),
    path('movies/<int:pk>/', views.movie_detail, name='movie_detail'),
    path('reviews/', views.review_list, name='review_list'),
    path('book-ticket/<int:movie_id>/', views.book_ticket, name='book_ticket'),
    path('confirm-booking/<int:booking_id>/', views.confirm_booking, name='confirm_booking'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]