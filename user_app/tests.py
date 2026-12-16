from django.contrib.auth import get_user_model
from django.db import IntegrityError
from django.test import TestCase
from django.urls import reverse

from .forms import LoginForm, RegisterForm


#Athentication form tests
class AuthenticationFormTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="testuser",
            phone_number="1234567890",
            email="test@email.com",
            password="secure-password",
        )

    def test_login_form_accepts_matching_phone_and_password(self):
        form = LoginForm(data={
            "phone_number": "1234567890",
            "password": "secure-password",
        })

        self.assertTrue(form.is_valid())
        self.assertEqual(form.user, self.user)

    def test_login_form_rejects_wrong_password(self):
        form = LoginForm(data={
            "phone_number": "1234567890",
            "password": "wrong-password",
        })

        self.assertFalse(form.is_valid())
        self.assertIn("password", form.errors)

    def test_register_form_matches_passwords(self):
        form = RegisterForm(data={
            "username": "newuser",
            "phone_number": "0987654321",
            "email": "new@email.com",
            "password": "secure-password",
            "password2": "different-password",
        })

        self.assertFalse(form.is_valid())
        self.assertIn("password2", form.errors)


class AuthenticationViewTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="testuser",
            phone_number="1234567890",
            email="test@email.com",
            password="secure-password",
        )

    def test_login_view_logs_in_by_phone_number(self):
        response = self.client.post(reverse("user:login"), {
            "phone_number": "1234567890",
            "password": "secure-password",
        })

        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, reverse("blog:home"))
        self.assertEqual(int(self.client.session["_auth_user_id"]), self.user.pk)

    def test_register_template_uses_register_form_fields(self):
        response = self.client.get(reverse("user:register"))

        self.assertContains(response, 'name="username"', html=False)
        self.assertContains(response, 'name="phone_number"', html=False)
        self.assertContains(response, 'name="password2"', html=False)

#User model tests
class UserManagerTests(TestCase):
    def test_create_user(self):
        User = get_user_model()
        user = User.objects.create_user(
            username="testuser",
            phone_number="1234567890",
            email="test@email.com",
            password="tee",
        )

        self.assertEqual(user.username, "testuser")
        self.assertEqual(user.phone_number, "1234567890")
        self.assertEqual(user.email, "test@email.com")
        self.assertTrue(user.is_active)
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)
        self.assertTrue(user.check_password("tee"))

    def test_create_superuser(self):
        User = get_user_model()
        admin_user = User.objects.create_superuser(
            username="superuser",
            phone_number="09123456789",
            email="supertest@gmail.com",
            password="super",
        )

        self.assertEqual(admin_user.username, "superuser")
        self.assertEqual(admin_user.phone_number, "09123456789")
        self.assertEqual(admin_user.email, "supertest@gmail.com")
        self.assertTrue(admin_user.is_active)
        self.assertTrue(admin_user.is_superuser)
        self.assertTrue(admin_user.is_staff)
        self.assertTrue(admin_user.check_password("super"))

    def test_create_user_hashes_password(self):
        User = get_user_model()
        user = User.objects.create_user(
            username="testuser",
            phone_number="1234567890",
            password="secure-password",
        )

        self.assertTrue(user.check_password("secure-password"))
        self.assertFalse(user.check_password("wrong-password"))

    def test_create_user_requires_username(self):
        User = get_user_model()

        with self.assertRaises(ValueError):
            User.objects.create_user(username="", phone_number="1234567890")

    def test_create_user_requires_phone_number(self):
        User = get_user_model()

        with self.assertRaises(ValueError):
            User.objects.create_user(username="testuser", phone_number="")

    def test_create_superuser_requires_staff(self):
        User = get_user_model()

        with self.assertRaises(ValueError):
            User.objects.create_superuser(
                username="superuser",
                phone_number="09123456789",
                password="super",
                is_staff=False,
            )

    def test_phone_number_is_unique(self):
        User = get_user_model()
        User.objects.create_user(
            username="first",
            phone_number="1234567890",
            password="password",
        )

        with self.assertRaises(IntegrityError):
            User.objects.create_user(
                username="second",
                phone_number="1234567890",
                password="password",
            )

#Dashboard view test
class UserDashBoardViewTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="testuser",
            phone_number="1234567890",
            email="testuser@example.com",
            password="secure-password"
        )

    def test_dashboard_view_requires_login(self):
        response = self.client.get(reverse("user:dashboard"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("user:login"), response.url)

    def test_dashboard_view_authenticated_user(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("user:dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Welcome to your dashboard, testuser!")