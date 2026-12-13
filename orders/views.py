# Views for listing, creating, inspecting, cancelling, and deleting orders.
from django.http import Http404, JsonResponse
from django.shortcuts import render
from django.urls import reverse
from django.views.decorators.http import require_POST

SAMPLE_ORDERS = [
    {
        "id": 101,
        "customer": "Aarav Sen",
        "item": "Classic Spiral Notebook",
        "quantity": 2,
        "total": 9.00,
        "status": "Confirmed",
    },
    {
        "id": 102,
        "customer": "Meera Roy",
        "item": "LED Study Desk Lamp",
        "quantity": 1,
        "total": 24.00,
        "status": "Pending",
    },
    {
        "id": 103,
        "customer": "Rohan Das",
        "item": "Fine Gel Pen Set",
        "quantity": 3,
        "total": 20.97,
        "status": "Delivered",
    },
]


def _get_order(pk):
    for order in SAMPLE_ORDERS:
        if order["id"] == pk:
            return order
    raise Http404("Order not found")


def order_list(request):
    status_filter = request.GET.get("status", "").strip()
    orders = SAMPLE_ORDERS
    if status_filter and status_filter.lower() != "all":
        orders = [o for o in orders if o["status"].lower() == status_filter.lower()]

    return render(
        request,
        "orders/order_list.html",
        {
            "orders": orders,
            "status_filter": status_filter or "All",
            "status_options": ["All", "Confirmed", "Pending", "Delivered", "Cancelled"],
            "products_url": reverse("products:product_list"),
        },
    )


def order_detail(request, pk):
    order = _get_order(pk)
    return render(
        request,
        "orders/order_detail.html",
        {
            "order": order,
            "orders_url": reverse("orders:order_list"),
            "json_url": reverse("orders:order_json", kwargs={"pk": pk}),
        },
    )


def order_json(request, pk):
    order = _get_order(pk)
    return JsonResponse({"ok": True, "order": order})


@require_POST
def create_order(request):
    customer = request.POST.get("customer", "").strip() or "Guest Customer"
    item = request.POST.get("item", "").strip() or "Classic Spiral Notebook"
    try:
        quantity = max(1, int(request.POST.get("quantity", 1)))
    except ValueError:
        quantity = 1
    try:
        unit_price = float(request.POST.get("price", 4.50))
    except ValueError:
        unit_price = 4.50

    next_id = max((o["id"] for o in SAMPLE_ORDERS), default=100) + 1
    new_order = {
        "id": next_id,
        "customer": customer,
        "item": item,
        "quantity": quantity,
        "total": round(unit_price * quantity, 2),
        "status": "Confirmed",
    }
    SAMPLE_ORDERS.append(new_order)
    return JsonResponse({"ok": True, "order": new_order}, status=201)


@require_POST
def cancel_order(request, pk):
    order = _get_order(pk)
    order["status"] = "Cancelled"
    return JsonResponse({"ok": True, "order": order})


@require_POST
def delete_order(request, pk):
    for idx, order in enumerate(SAMPLE_ORDERS):
        if order["id"] == pk:
            removed = SAMPLE_ORDERS.pop(idx)
            return JsonResponse({"ok": True, "deleted_id": removed["id"], "order": removed})
    raise Http404("Order not found")
