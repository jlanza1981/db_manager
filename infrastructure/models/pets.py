from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo

class Mascotas(Modelo):
    descripcion = models.TextField(
        null=False, blank=False, verbose_name=_('Nombre de Macosta'))

    def __str__(self):
        return self.descripcion

    class Meta:
        db_table = 'alojamiento_mascota'
        verbose_name = _('mascota')
        verbose_name_plural = _('mascotas')