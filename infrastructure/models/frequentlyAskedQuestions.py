from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.multimedia import Multimedia
from infrastructure.models.sections import Secciones


class PreguntasFrecuentes(Modelo):
    secciones = models.ForeignKey(
        Secciones,
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        verbose_name=_('Sección de la Pagina'))

    pregunta = models.CharField(
        max_length=100,
        null=False,
        blank=False,
        unique=True,
        verbose_name=_('Pregunta'))
    respuesta = models.TextField(
        null=True, blank=True, verbose_name=_('Respuesta'))
    multimedia = models.ManyToManyField(Multimedia)

    def __str__(self):
        return self.pregunta

    class Meta:
        db_table = 'preguntas_frecuentes'
        verbose_name = _('Pregunta Frecuente')
        verbose_name_plural = _('Preguntas Frecuentes')