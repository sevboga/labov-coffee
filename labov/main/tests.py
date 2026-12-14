from django.test import TestCase
from django.template.loader import render_to_string
from django.contrib.auth.models import User, Group, Permission
from eshop.models import Category, SubCategory, Product, Order, Rating


#the tests run on an empty database
class LabovTests(TestCase):
    def setUp(self):
        category = Category.objects.create(name="Clothing")
        subcategory = SubCategory.objects.create(category=category, name="T-shirts")
        self.product = Product.objects.create(subcategory=subcategory, name="LaBov T-shirt", price=18, quantity=5)
        self.user = User.objects.create_user("tester", password="Coffee!2026x")
        self.user.groups.add(Group.objects.get_or_create(name="Users")[0])

    #1st test page that does not exist = 404 page
    def test_404_page(self):
        response = self.client.get("/hello_professor/")
        self.assertEqual(response.status_code, 404)
        self.assertContains(response, "This page does not exist", status_code=404)

    #2nd test page 500 works on its own
    def test_500_page(self):
        self.assertIn("Something went wrong", render_to_string("500.html"))

    #3rd test visitor is sent to the login page when opening the profile
    def test_profile_needs_login(self):
        response = self.client.get("/profile/")
        self.assertRedirects(response, "/login/?next=/profile/")

    #4th simple user cannot open adminpages
    def test_user_cannot_open_staff_pages(self):
        self.client.login(username="tester", password="Coffee!2026x")
        response = self.client.get("/staff/")
        self.assertEqual(response.status_code, 403)

    #5th checkout saves the order with its items and reduces the stock
    def test_checkout_saves_order(self):
        self.client.login(username="tester", password="Coffee!2026x")
        self.client.post(f"/eshop/cart/add/{self.product.id}/")
        self.client.post(f"/eshop/cart/add/{self.product.id}/")
        self.client.post("/eshop/checkout/")
        order = Order.objects.get(user=self.user)
        self.assertEqual(order.items.count(), 1)
        self.assertEqual(order.total, 36)
        self.product.refresh_from_db()
        self.assertEqual(self.product.quantity, 3)

    #6th logged in users can rate any new rating replases the last
    def test_rating(self):
        response = self.client.post(f"/eshop/rate/{self.product.id}/", {"stars": "5"})
        self.assertEqual(response.status_code, 403)
        self.client.login(username="tester", password="Coffee!2026x")
        self.client.post(f"/eshop/rate/{self.product.id}/", {"stars": "5"})
        self.client.post(f"/eshop/rate/{self.product.id}/", {"stars": "3"})
        self.assertEqual(Rating.objects.get(user=self.user, product=self.product).stars, 3)

    #7th searching finds products by name
    def test_search(self):
        response = self.client.get("/eshop/?q=t-shirt")
        self.assertContains(response, "LaBov T-shirt")
        response = self.client.get("/eshop/?q=bottle")
        self.assertNotContains(response, "LaBov T-shirt")

    #8th registration checks the form and registers new users
    def test_registration(self):
        self.client.post("/register/", {"username": "new", "email": "wrong", "password1": "1", "password2": "2"})
        self.assertFalse(User.objects.filter(username="new").exists())
        self.client.post("/register/",
                         {"username": "new", "email": "new@outlook.com", "first_name": "New", "last_name": "User",
                          "password1": "Coffee!2026x", "password2": "Coffee!2026x"})
        self.assertTrue(User.objects.get(username="new").groups.filter(name="Users").exists())

    #9th users see only their own orders in the profile
    def test_only_own_orders(self):
        other = User.objects.create_user("other", password="Coffee!2026x")
        Order.objects.create(user=other, total=99)
        self.client.login(username="tester", password="Coffee!2026x")
        response = self.client.get("/profile/")
        self.assertNotContains(response, "99")


    #10th the analytics data is only visible to admins
    def test_analytics_only_for_admins(self):
        self.client.login(username="tester", password="Coffee!2026x")
        self.assertEqual(self.client.get("/staff/analytics/data/").status_code, 403)
        admins = Group.objects.create(name="Administrators")
        admins.permissions.add(Permission.objects.get(codename="change_user"))
        self.user.groups.add(admins)
        response = self.client.get("/staff/analytics/data/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("best_selling", response.json())