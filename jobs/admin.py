from django.contrib import admin  # noqa: F401
from .models import EmploymentOpportunity, EmploymentOpportunityPosition

@admin.register(EmploymentOpportunity)
class EmploymentOpportunityAdmin(admin.ModelAdmin):
    list_display = ("id", "descripcion")
    search_fields = ("descripcion",)

@admin.register(EmploymentOpportunityPosition)
class EmploymentOpportunityPositionAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre_cargo", "vacante")
    search_fields = ("nombre_cargo", "descripcion_cargo")

