from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.countries import Paises
from infrastructure.models.multimedia import Multimedia


class EstudiaTrabaja(Modelo):

    pais = models.ManyToManyField(Paises)
    titulo = models.CharField(
        max_length=200, null=False, blank=False, verbose_name=_('Titulo'))
    descripcion = models.TextField(
        null=False, blank=False, verbose_name=_('Descripción'))
    multimedia = models.ManyToManyField(Multimedia)
    default = models.BooleanField(
        default=False, verbose_name=_('Speech de venta por defecto?'))


    def __str__(self):
        return self.titulo

    class Meta:
        db_table = 'estudia_trabaja'
        verbose_name = _('Estudia Trabaja')
        verbose_name_plural = _('Estudia Trabaja')