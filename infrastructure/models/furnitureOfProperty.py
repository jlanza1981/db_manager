from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.furniture import Mobiliarios
from infrastructure.models.immovables import Inmuebles


class InmueblesMobiliario(Modelo):

    cantidad = models.IntegerField(default=0, verbose_name=_('Cantidad'))
    mobiliario = models.ForeignKey(Mobiliarios, verbose_name=_('Mobiliario'),on_delete=models.PROTECT)
    inmueble = models.ForeignKey(Inmuebles, verbose_name=_('Inmueble'),on_delete=models.PROTECT)

    class Meta:
        db_table = 'inmuebles_mobiliario'
        verbose_name = _('Inmueble Mobiliario')
        verbose_name_plural = _('Inmuebles Mobiliario')