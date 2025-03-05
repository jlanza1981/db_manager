from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.categories import Categorias
from infrastructure.models.crmTypeCommission import TipoComision
from infrastructure.models.institution import Institucion


class Comisiones(Modelo):
    institucion = models.ManyToManyField(Institucion, verbose_name=_('Institucion'))
    categoria = models.ForeignKey(Categorias, on_delete=models.CASCADE, verbose_name=_('Categoria'))
    comisiones = models.ManyToManyField(TipoComision, through='ComisionesTipoComision', verbose_name=_('Comisiones'))
    terminos = models.TextField(blank=False, null=False)

    class Meta:
        db_table = 'comisiones'
        verbose_name = _('Comision')
        verbose_name_plural = _('Comisiones')