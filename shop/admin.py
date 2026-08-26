from django.contrib import admin
from .models import Product


class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'quantity', 'is_available', 'created_at')
    list_display_links = ('name',)
    search_fields = ('name', 'description', 'category')
    list_filter = ('category', 'is_available')
    sortable_by = ('price', 'quantity')
    list_editable = ('price',)
    list_per_page = 10
    date_hierarchy = 'created_at'
admin.site.register(Product, ProductAdmin)