from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.helpers.pathAndRename import path_and_rename
from infrastructure.models.baseModel import Modelo


class Mobiliarios(Modelo):
    def rename_archivo(self, filename):
        return path_and_rename("servicios", filename)

    descripcion = models.TextField(
        max_length=80, verbose_name=_('Descripción'))
    archivo = models.FileField(
        null=True,
        blank=True,
        upload_to=rename_archivo,
        verbose_name=_('Archivo'))

    def __str__(self):
        return self.descripcion

    class Meta:
        db_table = 'mobiliarios'
        verbose_name = _('Mobiliario')
        verbose_name_plural = _('Mobiliarios')