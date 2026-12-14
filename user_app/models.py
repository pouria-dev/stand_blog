from django.db import models
from django.contrib.auth.base_user import AbstractBaseUser, BaseUserManager
from django.utils.translation import gettext_lazy as _
# Create your models here.

class UserManager(BaseUserManager, AbstractBaseUser):
    """
    Customizing User model to store user information.
    where phone number is unique and email is optional.
    user name is unique and required. is pk 

    """
    def create_user(self, username, phone_number, email=None , **extra_fields):
        """
        Create and return a new user with the given username, phone number, and optional email.
        """
        if not username:
            raise ValueError(_('The Username must be set'))
        if not phone_number:
            raise ValueError(_('The Phone Number must be set'))

        user = self.model(username=username, phone_number=phone_number, email=email , **extra_fields)
        user.save(using="users_db")  # Specify the database to use for saving the user
        return user

    def create_superuser(self, username, phone_number, email=None, **extra_fields):
        """
        Create and return a new superuser with the given username, phone number, and optional email.
        """
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError(_('Superuser must have is_staff=True.'))
        if extra_fields.get('is_superuser') is not True:
            raise ValueError(_('Superuser must have is_superuser=True.'))
        super_user = self.create_user(username, phone_number, email, **extra_fields)
        super_user.save(using="users_db")  # Specify the database to use for saving
        return super_user
       