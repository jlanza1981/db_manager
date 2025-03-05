from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.afldoBaseModel import Modelo

class TraficosMonetizacion(Modelo):
    descripcion = models.CharField(
        max_length=150,
        blank=False,
        null=False
    )

    def __str__(self):
        return self.descripcion

    class Meta:
        db_table = 'afldo_trafico_monetizacion'
        verbose_name = _('Afiliado Tráfico y Monetización')