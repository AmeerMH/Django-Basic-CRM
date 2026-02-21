from django.contrib import admin

from .models import Customer

# Register your models here.

class CustomerAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'phone', 'city', 'state')
    search_fields = ('first_name', 'last_name', 'email')
    list_filter = ('city', 'state')

admin.site.register(Customer, CustomerAdmin)