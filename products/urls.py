# URL routes for the products application.
from django.urls import path
from . import views

app_name = "products"

urlpatterns = [
    path("", views.product_list, name="product_list"),
    path("search/", views.product_search, name="product_search"),
    path("categories/", views.product_categories, name="product_categories"),
    path("create-note/", views.create_product_note, name="create_product_note"),
    path("<int:pk>/", views.product_detail, name="product_detail"),
    path("<int:pk>/json/", views.product_json, name="product_json"),
]
