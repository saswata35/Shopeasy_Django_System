# Root URL routing for ShopEasy.
from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView

urlpatterns = [
    path("", RedirectView.as_view(pattern_name="products:product_list", permanent=False)),
    path("admin/", admin.site.urls),
    path("products/", include("products.urls")),
    path("orders/", include("orders.urls")),
    path("accounts/", include("accounts.urls")),
]
