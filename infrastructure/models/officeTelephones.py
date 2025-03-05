from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.offices import Oficinas


class OficinasTelefonos(Modelo):
    oficina = models.ForeignKey(
        Oficinas, null=False, blank=False, on_delete=models.CASCADE)
    numero = models.CharField(
        max_length=20, null=False, blank=False, verbose_name=_('Numero'))

    def __str__(self):
        return self.numero

    class Meta:
        db_table = 'oficinas_telefonos'
        verbose_name = _('Telefono de oficina')
        verbose_name_plural = _('Telefonos de oficinas')