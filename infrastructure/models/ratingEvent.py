from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.recreationalEvents import Evento
from infrastructure.models.users import Usuarios


class RatingEvento(Modelo):
	usuario = models.ManyToManyField(Usuarios)
	user_rating = models.DecimalField(max_digits=2, decimal_places=1)
	rating = models.DecimalField(max_digits=2, decimal_places=1)
	evento = models.ForeignKey(Evento, on_delete=models.CASCADE)

	class Meta:
		db_table = 'rating_evento'
		verbose_name = _('Calificación del Evento')
		verbose_name_plural = _('Calificaciones de los Eventos')