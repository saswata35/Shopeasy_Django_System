# Automated tests verifying routes, status codes, JSON responses, and POST restrictions.
from django.test import TestCase
from django.urls import reverse


class ProductEndpointsTests(TestCase):
    def test_product_list_200(self):
        response = self.client.get(reverse("products:product_list"))
        self.assertEqual(response.status_code, 200)

    def test_product_detail_200(self):
        response = self.client.get(reverse("products:product_detail", kwargs={"pk": 1}))
        self.assertEqual(response.status_code, 200)

    def test_product_json_200(self):
        response = self.client.get(reverse("products:product_json", kwargs={"pk": 1}))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["product"]["id"], 1)

    def test_product_search_query(self):
        response = self.client.get(reverse("products:product_search"), {"q": "pen"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "You searched for pen")

    def test_non_integer_pk_returns_404(self):
        response = self.client.get("/products/abc/")
        self.assertEqual(response.status_code, 404)

    def test_post_only_view_rejects_get_with_405(self):
        url = reverse("products:create_product_note")
        get_response = self.client.get(url)
        self.assertEqual(get_response.status_code, 405)
        post_response = self.client.post(url, {"note": "Test note"})
        self.assertEqual(post_response.status_code, 201)