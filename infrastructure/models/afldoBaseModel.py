from django.db import models

class Modelo(models.Model):
    class Meta:
        abstract = True
        get_latest_by = 'created_at'
        ordering = (
            '-created_at',
            '-updated_at',
        )
        default_permissions = ('add', 'change', 'delete', 'view')