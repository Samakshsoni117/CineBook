from django.shortcuts import render, get_object_or_404, redirect
from .models import Movie, Show, Booking
from django.http import HttpResponse 
import datetime
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required  # <-- THIS WAS MISSING

def home(request):
    # 1. Fetch all movies
    all_movies = Movie.objects.all().order_by('-release_date')
    context = { 'movies': all_movies }
    return render(request, 'home.html', context)

def movie_detail(request, movie_id):
    try:
        movie = get_object_or_404(Movie, id=movie_id)
        now = datetime.datetime.now()
        available_shows = Show.objects.filter(movie=movie, show_time__gte=now).order_by('theater__name', 'show_time')
        context = { 'movie': movie, 'shows': available_shows }
        return render(request, 'movie_detail.html', context)
    except Movie.DoesNotExist:
        return HttpResponse("Movie not found.")

# --- AUTH VIEWS ---

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) # Log them in immediately after sign up
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('home')

# --- BOOKING VIEWS ---

@login_required(login_url='/login/')
def seat_selection_view(request, show_id):
    show = get_object_or_404(Show, id=show_id)
    
    # Fetch all booked seats for this show
    bookings = Booking.objects.filter(show=show)
    booked_seats = []
    for booking in bookings:
        # booking.seat_numbers is a string like "A1,A2"
        booked_seats.extend(booking.seat_numbers.split(','))
        
    context = {
        'show': show,
        'booked_seats': booked_seats,
    }
    return render(request, 'seat_selection.html', context)

@login_required(login_url='/login/')
def book_ticket(request, show_id):
    if request.method == 'POST':
        show = get_object_or_404(Show, id=show_id)
        selected_seats = request.POST.get('selected_seats') # "A1,A2"
        
        if selected_seats:
            seat_list = selected_seats.split(',')
            num_seats = len(seat_list)
            total_price = num_seats * show.price
            
            # Create the booking
            booking = Booking.objects.create(
                user=request.user,
                show=show,
                seat_numbers=selected_seats,
                num_of_seats=num_seats,
                total_cost=total_price
            )
            # Redirect to the success page with the new booking ID
            return redirect('booking_success', booking_id=booking.id)
            
    return redirect('home')

@login_required(login_url='/login/')
def booking_success(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    return render(request, 'booking_success.html', {'booking': booking})