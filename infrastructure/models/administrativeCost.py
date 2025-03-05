from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.countries import Paises
from infrastructure.models.institution import Institucion


class CostoAdministrativo(Modelo):
    institucion = models.ForeignKey(Institucion, verbose_name=_('Institución'),on_delete=models.PROTECT)
    pais = models.ManyToManyField(Paises, verbose_name=_('Pais'))
    costo = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00,
        null=False,
        blank=False,
        verbose_name=_('costo administrativo de LC'))

    class Meta:
        db_table = 'institucion_costo_administrativo'