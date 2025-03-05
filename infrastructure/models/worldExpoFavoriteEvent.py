from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.citys import Ciudades
from infrastructure.models.countries import Paises
from infrastructure.models.users import Usuarios
from infrastructure.models.worldExpoEvent import EventoExpomundo


class FavoritoEventoExpomundo(Modelo):

    usuario = models.ForeignKey(Usuarios, on_delete=models.PROTECT)
    evento = models.ForeignKey(EventoExpomundo, on_delete=models.CASCADE)

    class Meta:
        db_table = 'favorito_evento_expomundo'
        verbose_name = _('Favorito evento expomundo')
        verbose_name_plural = _('Favoritos eventos expomundo')