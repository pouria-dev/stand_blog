from django.test import TestCase # TestCase is a subclass of unittest.TestCase
from django.contrib.auth import get_user_model

# Create your tests




class UserMangerTests(TestCase):
    """
    Customize User model which phone number is unique and email is optional.
    user name is unique and required. is pk 
    """
    def test_create_user(self):
        User = get_user_model()
        user = User.objects.create_user(username = "testuser", phone_number="1234567890", email="test@email.com", password="tee")
        self.assertEqual(user.username, "testuser")
        self.assertAlmostEqual(user.phone_number, "1234567890")
        self.assertEqual(user.email, "test@email.com")
        self.assertTrue(user.is_active)
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)

        with self.assertRaises(ValueError):
            user.objects.createsuper(username="")
        
        with self.assertRaises(ValueError):
            User.objects.create_user(phone_number="", email="test@email.com", password="tee")
       
        with self.assertRaises(TypeError):
            User.objects.create_user()

        with self.assertRaises(ValueError):
            User.objects.create_user(phone_number="")
       
        with self.assertRaises(ValueError):
            User.objects.create_user(password="")


    def test_create_superuser(self):
        User = get_user_model()
        admin_user = User.objects.create_superuser(username="superuser",phone_number="09123456789", email="supertest@gmail.com", password="super")
        
        self.assertAlmostEqual(admin_user.username , "superuser")
        self.assertAlmostEqual(admin_user.phone_number , "09123456789")
        self.assertEqual(admin_user.email, "supertest@gmail.com")
        self.assertTrue(admin_user.is_active)
        self.assertTrue(admin_user.is_superuser)
        self.assertTrue(admin_user.is_staff)


        with self.assertRaises(ValueError):
            admin_user.objects.createsuper(username="")
        
        with self.assertRaises(ValueError):
            User.objects.create_user(phone_number="", email="test@email.com", password="tee")
       
        with self.assertRaises(TypeError):
            User.objects.create_user()

        with self.assertRaises(ValueError):
            User.objects.create_user(phone_number="")
       
        with self.assertRaises(ValueError):
            User.objects.create_user(password="")


    def test_create_user_hashes_password(self):
        User = get_user_model()
        user = User.objects.create_user(
            username="testuser",
            phone_number="1234567890",
            password="secure-password",
        )

        self.assertTrue(user.check_password("secure-password"))
        self.assertFalse(user.check_password("wrong-password"))

