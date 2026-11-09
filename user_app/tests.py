from django.test import TestCase # TestCase is a subclass of unittest.TestCase
from django.contrib.auth import get_user_model

# Create your tests



class UserMangerTests(TestCase):
    def test_create_user(self):
        User = get_user_model()
        user = User.objects.create_user(email="test@email.com" , password="tee")
        self.assertEqual(user.email , "test@email.com")
        self.assertTrue(user.is_active)
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)

        with self.assertRaises(TypeError):
            User.objects.create_user()

        with self.assertRaises(TypeError):
            User.objects.create_user(email="")

        with self.assertRaises(ValueError):
            User.objects.create_user(email="" , password = "tee")


    def test_create_superuser(self):
        User = get_user_model()
        admin_user = User.objects.create_superuser(email="supertest@gmail.com" , password="super")

        self.assertEqual(admin_user , "supertest@gmail.com")
        self.assertTrue(admin_user.is_active)
        self.assertTrue(admin_user.is_superuser)
        self.assertTrue(admin_user.is_stuff)


        with self.assertRaises(ValueError):
            User.objects.create_superuser(
                email = "supertest@gmail.com" , password="super" , is_superuser=False
            )
