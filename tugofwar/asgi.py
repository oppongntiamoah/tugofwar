import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tugofwar.settings')

# Must call get_asgi_application() FIRST before importing anything else
# that touches Django models/apps — this avoids AppRegistryNotReady errors
from django.core.asgi import get_asgi_application
django_asgi_app = get_asgi_application()

from channels.routing import ProtocolTypeRouter, URLRouter
from channels.security.websocket import AllowedHostsOriginValidator
from game.routing import websocket_urlpatterns

application = ProtocolTypeRouter({
    'http': django_asgi_app,
    'websocket': URLRouter(websocket_urlpatterns),
})
