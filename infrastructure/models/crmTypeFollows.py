from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo

class TipoSeguimientos(Modelo):
    nombre = models.CharField(max_length=150)

    class Meta:
        db_table = 'tipo_seguimiento'
        verbose_name = _('Tipo Seguimiento')
        verbose_name_plural = _('Tipo de Seguimientos')