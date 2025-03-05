from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.integrationServicePlans import PlanServicioIntegracion
from infrastructure.models.users import Usuarios


class FavoritoPlanesIntegracion(Modelo):
	usuario = models.ForeignKey(Usuarios, on_delete=models.CASCADE)
	plan_integracion = models.ForeignKey(PlanServicioIntegracion, on_delete=models.CASCADE)

	class Meta:
		db_table = 'favorito_plan_integracion'
		verbose_name = _('Favorito de Plan de Integración')
		verbose_name_plural = _('Favoritos de Planes de Integración')