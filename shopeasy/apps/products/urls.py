from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    CategoryViewSet,
    ProductViewSet,
    post_only_view,
    product_detail_html,
    product_detail_json,
    product_list_html,
    product_search,
)

app_name = "products"

router = DefaultRouter()
router.register("categories", CategoryViewSet, basename="category")
router.register("api", ProductViewSet, basename="product-api")

urlpatterns = [
    path("", product_list_html, name="product-list-html"),
    path("search/", product_search, name="product-search"),
    path("post-only/", post_only_view, name="post-only"),
    path("<int:pk>/", product_detail_html, name="product-detail-html"),
    path("<int:pk>/json/", product_detail_json, name="product-detail-json"),
    path("", include(router.urls)),
]