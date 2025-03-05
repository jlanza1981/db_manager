from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.softDeletionModel import SoftDeletionModel
from infrastructure.models.categories import Categorias
from infrastructure.models.countries import Paises
from infrastructure.models.institution import Institucion


class InstitucionCalendario(SoftDeletionModel):
    nombre = models.CharField(
        max_length=100, verbose_name=_('Nombre del Calendario'))
    anno = models.CharField(max_length=100, default='', verbose_name=_('Periodo Academico'))
    institucion = models.ManyToManyField(Institucion)
    pais = models.ManyToManyField(Paises, verbose_name=_('Pais'))
    categoria = models.ForeignKey(
        Categorias,
        on_delete=models.PROTECT,
        default=1,
        verbose_name=_('Categorias'))

    class Meta:
        db_table = 'institucion_calendario'
        verbose_name = _('Calendario Institucion')
        verbose_name_plural = _('Calendarios Instituciones')
        get_latest_by = 'id'