from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.headquarters import Sedes
from infrastructure.models.marketingEventExhibitors import ExpositoresEventosMarketing
from infrastructure.models.marketingEvents import EventosMarketing
from infrastructure.models.users import Usuarios


class UsuariosEventos(Modelo):
    usuario = models.ForeignKey(Usuarios, null=True, blank=True,default=0, on_delete=models.PROTECT)
    evento = models.ForeignKey(EventosMarketing, null=True, blank=True, default=0, on_delete=models.CASCADE)
    evento_expositor = models.ForeignKey(
        ExpositoresEventosMarketing,
        related_name='usuarios_eventos_expositores',
        null=True,
        blank=True,
        on_delete=models.CASCADE
    )
    zoom_webinar_url = models.TextField(null=True, blank=True)
    escuela = models.ForeignKey(Sedes, null=True, blank=True, default=0, on_delete=models.PROTECT)
    sesion_estdiante = models.BooleanField(_('EventosProximos'), default=False)
    influencer = models.CharField(max_length=250, null=True, blank=True, default='', verbose_name=_('Influencer'))

    class Meta:
        db_table = 'usuario_evento'
        verbose_name = _('Usuario de Evento Zoom')
        verbose_name_plural = _('Usuarios de Eventos Zoom')