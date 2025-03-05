from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.users import Usuarios


class ContadorEventosPromocionales(Modelo):
    TIPOS = (
		('expositor', _('Expositor')),
		('general', _('General')),
	)
    usuario = models.ForeignKey(Usuarios, null=True, blank=True,default=0, on_delete=models.PROTECT)
    evento = models.IntegerField(blank=False, null=False, default=0, verbose_name=_('Evento Asociado'))
    tiempo = models.CharField(max_length=10,blank=False, null=False, default='', verbose_name=_('tiempo en el video'))
    tipo_evento = models.CharField(max_length=50, blank=False, null=False, choices=TIPOS)

    class Meta:
        db_table = 'usuario_promiconales_contador'
        verbose_name = _('contador de eventos maarketing en promocion')
        verbose_name_plural = _('contador de eventos maarketing en promociones')