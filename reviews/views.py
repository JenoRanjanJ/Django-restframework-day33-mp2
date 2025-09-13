from rest_framework import generics, filters, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework.pagination import LimitOffsetPagination
from django_filters.rest_framework import DjangoFilterBackend
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.core.paginator import Paginator
from .models import Movie, Review, Genre, Booking
from .serializers import MovieSerializer, ReviewSerializer, BookingSerializer
from .filters import MovieFilter, ReviewFilter, BookingFilter

# API Views
class MovieList(generics.ListAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = MovieFilter
    search_fields = ['title', 'actors', 'genres__name']
    ordering_fields = ['title', 'release_date', 'ticket_price']
    pagination_class = LimitOffsetPagination

class ReviewList(generics.ListAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_class = ReviewFilter
    ordering_fields = ['rating', 'date']
    pagination_class = LimitOffsetPagination

class BookingList(generics.ListCreateAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_class = BookingFilter
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

# Template Views
def home(request):
    movies = Movie.objects.all()[:6]  # Show 6 latest movies on home page
    return render(request, 'reviews/home.html', {'movies': movies})

def movie_list(request):
    movies = Movie.objects.all()
    movie_filter = MovieFilter(request.GET, queryset=movies)
    paginator = Paginator(movie_filter.qs, 12)  # Show 12 movies per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'reviews/movie_list.html', {'filter': movie_filter, 'page_obj': page_obj})

def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    reviews = Review.objects.filter(movie=movie)
    return render(request, 'reviews/movie_detail.html', {'movie': movie, 'reviews': reviews})

@login_required
def book_ticket(request, movie_id):
    movie = get_object_or_404(Movie, pk=movie_id)
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        show_time = request.POST.get('show_time')
        total_price = movie.ticket_price * quantity
        
        booking = Booking.objects.create(
            user=request.user,
            movie=movie,
            show_time=show_time,
            quantity=quantity,
            total_price=total_price
        )
        return redirect('confirm_booking', booking_id=booking.id)
    
    return render(request, 'reviews/book_ticket.html', {'movie': movie})

@login_required
def confirm_booking(request, booking_id):
    booking = get_object_or_404(Booking, pk=booking_id, user=request.user)
    return render(request, 'reviews/confirm_booking.html', {'booking': booking})

def review_list(request):
    reviews = Review.objects.all()
    review_filter = ReviewFilter(request.GET, queryset=reviews)
    paginator = Paginator(review_filter.qs, 10)  # Show 10 reviews per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'reviews/review_list.html', {'filter': review_filter, 'page_obj': page_obj})

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'reviews/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'reviews/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def book_ticket(request, movie_id):
    movie = get_object_or_404(Movie, pk=movie_id)
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        show_time_str = request.POST.get('show_time')
        
        # Convert string to datetime object
        from django.utils.dateparse import parse_datetime
        show_time = parse_datetime(show_time_str)
        
        if not show_time:
            return render(request, 'reviews/book_ticket.html', {
                'movie': movie,
                'error': 'Invalid date/time format'
            })
        
        total_price = movie.ticket_price * quantity
        
        booking = Booking.objects.create(
            user=request.user,
            movie=movie,
            show_time=show_time,
            quantity=quantity,
            total_price=total_price
        )
        return redirect('confirm_booking', booking_id=booking.id)
    
    return render(request, 'reviews/book_ticket.html', {'movie': movie})