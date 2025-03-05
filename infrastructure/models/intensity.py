from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.softDeletionModel import SoftDeletionModel
from infrastructure.models.countries import Paises
from infrastructure.models.institution import Institucion


class Intensidad(SoftDeletionModel):
    nombre = models.CharField(
        max_length=60, verbose_name=_('Nombre de la Intensidad'))
    descripcion = models.TextField(
        null=True, blank=True, verbose_name=_('Descripción de la Intensidad'))
    posicion = models.PositiveIntegerField(
        null=False, blank=False, default=1, verbose_name=_('Posición'))
    institucion = models.ManyToManyField(
        Institucion, verbose_name=_('Institución'))
    pais = models.ManyToManyField(Paises, verbose_name=_('Pais'))
    url = models.SlugField(max_length=250, default='', null=False, blank=False)

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'intensidades'
        verbose_name = _('Intensidad')
        verbose_name_plural = _('Intensidades')
        get_latest_by = 'created_at'