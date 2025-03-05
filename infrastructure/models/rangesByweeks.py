from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo

class RangosSemanas(Modelo):
    id_grupo = models.IntegerField(
        default=0, null=False, blank=False, verbose_name=_('Id de Grupo'))
    semana1 = models.IntegerField(
        default=True, null=True, verbose_name=_('Semana 1'))
    semana2 = models.CharField(
        max_length=2, default=True, null=True, verbose_name=_('Semana 2'))

    class Meta:
        db_table = 'rangos_semanas'
        verbose_name = _('Rangos de Semanas')
        verbose_name_plural = _('Rangos de Semanas')
        get_latest_by = 'id_grupo'