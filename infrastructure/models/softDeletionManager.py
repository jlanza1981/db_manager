from django.db import models

from infrastructure.models.SoftDeletionQuerySet import SoftDeletionQuerySet


class SoftDeletionManager(models.Manager):
    def __init__(self, *args, **kwargs):
        self.alive_only = kwargs.pop('alive_only', True)
        super(SoftDeletionManager, self).__init__(*args, **kwargs)

    def get_queryset(self):
        if self.alive_only:
            return SoftDeletionQuerySet(self.model).filter(activo=True)
        return SoftDeletionQuerySet(self.model).filter(activo=False)

    def hard_delete(self):
        return self.get_queryset().hard_delete()