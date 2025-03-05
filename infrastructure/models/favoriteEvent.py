from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.recreationalEvents import Evento
from infrastructure.models.users import Usuarios


class FavoritoEvento(Modelo):
	usuario = models.ForeignKey(Usuarios, on_delete=models.CASCADE)
	evento = models.ForeignKey(Evento, on_delete=models.CASCADE)

	class Meta:
		db_table = 'favorito_evento'
		verbose_name = _('Favorito de Evento')
		verbose_name_plural = _('Favoritos de Eventos')