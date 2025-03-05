from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.afldoBaseModel import Modelo
from infrastructure.models.afldoQuestions import Preguntas


class Opciones(Modelo):
    pregunta = models.ForeignKey(
        Preguntas, null=False, blank=False,
        on_delete=models.CASCADE,
        related_name='opciones'
    )
    descripcion = models.CharField(
        max_length=200,
        default='',
        null=False,
        blank=False,
        verbose_name=_('Opcion de pregunta'))

    def __str__(self):
        return '%s %s' % (self.pregunta.descripcion, self.descripcion)

    class Meta:
        db_table = 'afldo_opciones'
        verbose_name = _('Afiliado Opcion')
        verbose_name_plural = _('Afiliado Opciones')