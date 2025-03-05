from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.afldoAffiliates import Afiliados
from infrastructure.models.afldoBaseModel import Modelo
from infrastructure.models.crmUsersAdvisors import UsuariosAsesores
from infrastructure.models.users import Usuarios


class ReferidosAfiliados(Modelo):
    usuario = models.ForeignKey(
        Usuarios, null=False, blank=False,
        on_delete=models.PROTECT
    )
    afiliado = models.ForeignKey(
        Afiliados, null=True, blank=True,
        on_delete=models.PROTECT
    )
    asesor = models.ForeignKey(
        UsuariosAsesores, null=True, blank=True,
        on_delete=models.CASCADE
    )

    class Meta:
        db_table = 'afldo_referidos_afiliados'
        verbose_name = _('Afiliado Referido de Afiliado')
        verbose_name_plural = _('Afiliado Referidos de Afiliados')
        unique_together = (('usuario', 'afiliado'),)