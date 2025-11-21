from django.contrib import admin
from .models import ApiKeySystem, System

@admin.register(ApiKeySystem)
class ApiKeySystemAdmin(admin.ModelAdmin):
    list_display = ("id", "system", "name", "key_prefix", "is_active", "expires_at", "last_used_at")
    list_filter = ("is_active", "system")
    search_fields = ("key_prefix", "name", "system__nombre")
    readonly_fields = ("hashed_key", "last_used_at", "revoked_at", "created_at", "updated_at")

@admin.register(System)
class SystemAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "tipo")
    search_fields = ("nombre", "tipo")

