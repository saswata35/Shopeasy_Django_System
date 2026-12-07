from django.urls import path, include  # type: ignore[reportMissingImports]
from rest_framework.routers import DefaultRouter  # type: ignore[reportMissingImports]
from .views import OrderViewSet

router = DefaultRouter()
router.register("", OrderViewSet, basename="order")

urlpatterns = [
    path("", include(router.urls)),
]