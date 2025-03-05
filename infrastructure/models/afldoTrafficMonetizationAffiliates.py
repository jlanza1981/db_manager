from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.afldoAffiliates import Afiliados
from infrastructure.models.afldoBaseModel import Modelo
from infrastructure.models.afldoTrafficMonetization import TraficosMonetizacion


class TraficoAfiliados(Modelo):

    afiliado = models.ForeignKey(
        Afiliados,
        blank=False,
        null=False,
        on_delete=models.PROTECT
    )
    trafico = models.ForeignKey(
        TraficosMonetizacion,
        blank=False,
        null=False,
        on_delete=models.PROTECT
    )
    class Meta:
        unique_together = ('afiliado','trafico')
        db_table = 'afldo_trafico_afiliados'
        verbose_name = _('Afiliado Trafico por Perfil')
        verbose_name_plural = _('Afiliado Trafico por Perfiles')