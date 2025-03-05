from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo


class TiposCredenciales(Modelo):
    nombre = models.CharField(
        max_length=100,
        null=False,
        blank=False,
        verbose_name=_('Nombre de la Credencial'))

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'tipos_credenciales'
        get_latest_by = 'id'
