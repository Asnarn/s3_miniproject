# college_chatbot_project/asgi.py

import os
from django.core.asgi import get_asgi_application
from channels.auth import AuthMiddlewareStack
from channels.routing import ProtocolTypeRouter, URLRouter
from college_chatbot_project import routing # Import your new routing file

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_chatbot_project.settings')

application = ProtocolTypeRouter({
    "http": get_asgi_application(), # Standard HTTP requests (for templates, admin, etc.)
    "websocket": AuthMiddlewareStack( # Apply auth (optional, but good practice)
        URLRouter(
            routing.websocket_urlpatterns # Your bot routing
        )
    ),
})