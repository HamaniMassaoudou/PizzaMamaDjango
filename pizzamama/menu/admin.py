from django.contrib import admin
from .models import Pizza

class PizzaAdmin(admin.ModelAdmin):
    list_display = ('nom', 'ingredients', 'prix', 'vegetarien')
    search_fields = ('nom', 'ingredients')
# Register your models here.
admin.site.register(Pizza, PizzaAdmin)
