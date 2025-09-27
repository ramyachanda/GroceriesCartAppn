from django.contrib import admin
from myapp.models import Item
# Register your models here.
class ItemsAdmin(admin.ModelAdmin):
    list_display = ['name','quantity','price']
admin.site.register(Item,ItemsAdmin)