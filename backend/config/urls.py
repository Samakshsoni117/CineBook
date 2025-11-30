from django.contrib import admin
from django.urls import path, include  # <-- Make sure 'include' is imported

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Add this line:
    # This tells Django to send any request that is NOT '/admin/'
    # to be handled by the 'api.urls' file.
    path('', include('api.urls')), 
]