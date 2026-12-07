from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.views.decorators.http import require_POST
from rest_framework import permissions, viewsets

from .models import Category, Product
from .serializers import CategorySerializer, ProductSerializer


class IsAdminOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return bool(request.user and request.user.is_staff)


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAdminOrReadOnly]


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.filter(is_active=True).select_related("category")
    serializer_class = ProductSerializer
    permission_classes = [IsAdminOrReadOnly]


# --- HTML & Utility Views (Items 15–19) ---

def product_list_html(request):
    products = Product.objects.filter(is_active=True).select_related("category")
    return render(request, "products/product_list.html", {"products": products})


def product_detail_html(request, pk: int):
    # pk is typed as int in URL route, so /products/abc/ fails URL conversion and returns 404
    product = get_object_or_404(Product, pk=pk, is_active=True)
    return render(request, "products/product_detail.html", {"product": product})


def product_detail_json(request, pk: int):
    product = get_object_or_404(Product, pk=pk, is_active=True)
    return JsonResponse({
        "id": product.id,
        "name": product.name,
        "category": product.category.name,
        "price": str(product.price),
        "stock": product.stock,
        "detail_url": reverse("products:product-detail-html", kwargs={"pk": product.pk}),
    })


def product_search(request):
    q = request.GET.get("q", "")
    return HttpResponse(f"You searched for {q}")


@require_POST
def post_only_view(request):
    return JsonResponse({"status": "accepted", "method": request.method})