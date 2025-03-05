from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo

class TipoComision(Modelo):
    nombre = models.CharField(max_length=150)

    class Meta:
        db_table = 'tipo_comision'
        verbose_name = _('Tipo Comision')
        verbose_name_plural = _('Tipo de Comisiones')