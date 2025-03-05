from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.afldoBaseModel import Modelo

class Preguntas(Modelo):
    descripcion = models.CharField(
        max_length=200,
        default='',
        null=False,
        blank=False,
        verbose_name=_('Pregunta'))

    def __str__(self):
        return self.descripcion

    class Meta:
        db_table = 'afldo_preguntas'
        verbose_name = _('Pregunta')
        verbose_name_plural = _('Preguntas')