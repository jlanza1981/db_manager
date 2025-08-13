from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
TIPO_CHOICE = (
    ('E', 'Estatus'),
    ('S', 'Seguimiento'),
)
class TipoSeguimientos(Modelo):
    nombre = models.CharField(max_length=150)
    tipo        = models.CharField(max_length=1, choices=TIPO_CHOICE, default='S', verbose_name=_('Tipo'))
    code      = models.CharField(max_length=3, unique=True, verbose_name=_('Código'))
    posicion = models.PositiveSmallIntegerField(default=0, verbose_name=_('Posicion'))

    class Meta:
        db_table = 'tipo_seguimiento'
        verbose_name = _('Tipo Seguimiento')
        verbose_name_plural = _('Tipo de Seguimientos')