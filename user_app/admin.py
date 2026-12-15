from django.contrib import admin
from .models import User

# Register your models here.

class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'phone_number', 'email', 'is_staff', 'is_active')
    list_filter = ('is_staff', 'is_active')
    search_fields = ('username', 'phone_number', 'email')
    ordering = ('username',)
    filter_horizontal = ('groups', 'user_permissions')
    search_fields = ('username', 'phone_number', 'email')
    
    

admin.site.register(User, UserAdmin)