# Views for product list, detail, JSON response, categories, search query, and POST-only endpoint.
from django.db.utils import OperationalError, ProgrammingError
from django.http import Http404, HttpResponse, JsonResponse
from django.shortcuts import render
from django.urls import reverse
from django.views.decorators.http import require_POST
from .models import Product

FALLBACK_PRODUCTS = [
    {
        "id": 1,
        "name": "Classic Spiral Notebook",
        "category": "Stationery",
        "price": 4.50,
        "description": "160 ruled pages with durable matte cover.",
        "in_stock": True,
    },
    {
        "id": 2,
        "name": "Fine Gel Pen Set",
        "category": "Stationery",
        "price": 6.99,
        "description": "Smooth 0.5mm black and blue ink pens.",
        "in_stock": True,
    },
    {
        "id": 3,
        "name": "LED Study Desk Lamp",
        "category": "Workspace",
        "price": 24.00,
        "description": "Three brightness modes with USB-C power input.",
        "in_stock": True,
    },
    {
        "id": 4,
        "name": "Insulated Steel Bottle",
        "category": "Everyday",
        "price": 15.50,
        "description": "Keeps drinks cold for 24 hours or hot for 12 hours.",
        "in_stock": False,
    },
]


def _all_products():
    try:
        db_items = list(Product.objects.all())
        if db_items:
            return [
                {
                    "id": item.id,
                    "name": item.name,
                    "category": item.category,
                    "price": float(item.price),
                    "description": item.description,
                    "in_stock": item.in_stock,
                }
                for item in db_items
            ]
    except (OperationalError, ProgrammingError):
        pass
    return FALLBACK_PRODUCTS


def _find_product(pk):
    for product in _all_products():
        if product["id"] == pk:
            return product
    raise Http404(f"Product with id={pk} does not exist.")


def product_list(request):
    query = request.GET.get("q", "").strip().lower()
    products = _all_products()
    if query:
        products = [
            p for p in products
            if query in p["name"].lower() or query in p["category"].lower()
        ]
    return render(
        request,
        "products/product_list.html",
        {
            "products": products,
            "query": request.GET.get("q", ""),
            "search_url": reverse("products:product_search"),
            "post_note_url": reverse("products:create_product_note"),
        },
    )


def product_detail(request, pk):
    product = _find_product(pk)
    return render(
        request,
        "products/product_detail.html",
        {
            "product": product,
            "list_url": reverse("products:product_list"),
            "json_url": reverse("products:product_json", kwargs={"pk": pk}),
            "post_note_url": reverse("products:create_product_note"),
        },
    )


def product_json(request, pk):
    product = _find_product(pk)
    return JsonResponse({"ok": True, "product": product})


def product_categories(request):
    categories = sorted({p["category"] for p in _all_products()})
    return JsonResponse({"ok": True, "categories": categories})


def product_search(request):
    q = request.GET.get("q", "")
    return HttpResponse(f"You searched for {q}")


@require_POST
def create_product_note(request):
    note_text = request.POST.get("note", "").strip()
    if request.headers.get("x-requested-with") == "XMLHttpRequest":
        return JsonResponse(
            {"ok": True, "message": "POST request accepted", "note": note_text},
            status=201,
        )
    return HttpResponse(f"POST accepted: {note_text or 'Note saved'}", status=201)
