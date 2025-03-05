from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo


class CategoriasEvento(Modelo):
    descripcion = models.TextField(
        verbose_name=_('descripcion de la categoría'))

    def __str__(self):
        return self.descripcion

    class Meta:
        db_table = 'categorias_evento'
        verbose_name = _('categoria de evento')
        verbose_name_plural = _('categorias de evento')