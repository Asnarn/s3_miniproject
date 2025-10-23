from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'), 
    # Must point to the newly renamed view function
    path('get_response/', views.get_bot_response_api, name='get_bot_response'), 
]