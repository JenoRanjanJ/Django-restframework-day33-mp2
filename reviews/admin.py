from django.contrib import admin
from .models import Movie, Review, Genre, Booking

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ['title', 'director', 'release_date', 'ticket_price']
    list_filter = ['genres', 'release_date']
    search_fields = ['title', 'director', 'actors']

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['movie', 'reviewer', 'rating', 'date']
    list_filter = ['rating', 'date']
    search_fields = ['movie__title', 'reviewer__username']

@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['user', 'movie', 'show_time', 'quantity', 'total_price']
    list_filter = ['show_time', 'booked_at']
    search_fields = ['user__username', 'movie__title']