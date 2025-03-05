from django.utils.translation import gettext_lazy as _
from infrastructure.models.softDeletionManager import SoftDeletionManager
from infrastructure.models.baseModel import Modelo

from django.db import models

class SoftDeletionModel(Modelo):
    activo = models.BooleanField(null=False, blank=False, default=True, verbose_name=_('Activo'))

    objects = SoftDeletionManager()
    all_objects = SoftDeletionManager(alive_only=False)

    class Meta:
        abstract = True

    def delete(self):
        self.activo = False
        self.save()

    def hard_delete(self):
        super(SoftDeletionModel, self).delete()