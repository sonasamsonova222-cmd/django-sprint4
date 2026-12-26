from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin

from .models import Category, Comment, Location, Post


User = get_user_model()


class BlogUserAdmin(UserAdmin):
    pass


admin.site.unregister(User)
admin.site.register(User, BlogUserAdmin)
admin.site.register([Category, Comment, Location, Post])
