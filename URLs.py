from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AccountViewSet

# Create a router and register our ViewSet with it.
router = DefaultRouter()
router.register(r'accounts', AccountViewSet, basename='account')

# The API URLs are now determined automatically by the router.
urlpatterns = [
    path('', include(router.urls)),
]
