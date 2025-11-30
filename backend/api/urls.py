from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('movie/<int:movie_id>/', views.movie_detail, name='movie_detail'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Booking URLs
    path('show/<int:show_id>/seats/', views.seat_selection_view, name='seat_selection'),
    path('show/<int:show_id>/book/', views.book_ticket, name='book_ticket'),
    
    # NEW URL
    path('booking/success/<int:booking_id>/', views.booking_success, name='booking_success'),
]