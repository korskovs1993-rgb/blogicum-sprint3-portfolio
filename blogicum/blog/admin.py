from django.contrib import admin

from .models import Category, Location, Post


class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'pub_date', 'is_published')


class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'is_published')


class LocationAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_published')


admin.site.register(Category, CategoryAdmin)
admin.site.register(Location, LocationAdmin)
admin.site.register(Post, PostAdmin)
