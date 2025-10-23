from django.contrib import admin
from django.urls import path, include  # <-- Make sure 'include' is imported

urlpatterns = [
    path('admin/', admin.site.urls),
    # This line includes all URL patterns from bot_app.urls
    path('', include('bot_app.urls')), 
]