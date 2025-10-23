# college_chatbot_project/routing.py

from django.urls import re_path
from channels.routing import ProtocolTypeRouter, URLRouter
from bot_app import consumers

# Defines the mapping for WebSocket connections
websocket_urlpatterns = [
    # The WebSocket connection will be established at 'ws://yourcollege.com/ws/chat/'
    re_path(r'ws/chat/$', consumers.ChatbotConsumer.as_asgi()),
]

# The main application router
application = ProtocolTypeRouter({
    # We only handle WebSocket connections for the bot
    "websocket": URLRouter(websocket_urlpatterns),
})