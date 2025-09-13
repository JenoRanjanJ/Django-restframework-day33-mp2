import django_filters
from .models import Movie, Review, Booking

class MovieFilter(django_filters.FilterSet):
    title = django_filters.CharFilter(lookup_expr='icontains')
    actors = django_filters.CharFilter(lookup_expr='icontains')
    genres = django_filters.CharFilter(field_name='genres__name', lookup_expr='icontains')
    min_price = django_filters.NumberFilter(field_name='ticket_price', lookup_expr='gte')
    max_price = django_filters.NumberFilter(field_name='ticket_price', lookup_expr='lte')
    
    class Meta:
        model = Movie
        fields = ['title', 'genres', 'actors', 'min_price', 'max_price']

class ReviewFilter(django_filters.FilterSet):
    movie = django_filters.CharFilter(field_name='movie__title', lookup_expr='icontains')
    reviewer = django_filters.CharFilter(field_name='reviewer__username', lookup_expr='icontains')
    min_rating = django_filters.NumberFilter(field_name='rating', lookup_expr='gte')
    max_rating = django_filters.NumberFilter(field_name='rating', lookup_expr='lte')
    
    class Meta:
        model = Review
        fields = ['movie', 'reviewer', 'min_rating', 'max_rating']

class BookingFilter(django_filters.FilterSet):
    movie = django_filters.CharFilter(field_name='movie__title', lookup_expr='icontains')
    user = django_filters.CharFilter(field_name='user__username', lookup_expr='icontains')
    min_price = django_filters.NumberFilter(field_name='total_price', lookup_expr='gte')
    max_price = django_filters.NumberFilter(field_name='total_price', lookup_expr='lte')
    
    class Meta:
        model = Booking
        fields = ['movie', 'user', 'min_price', 'max_price']