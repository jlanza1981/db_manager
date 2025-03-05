from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.offices import Oficinas


class CargosOportunidadEmpleo(Modelo):
    nombre_cargo = models.CharField(
        max_length=100, null=False, blank=False, verbose_name=_('Cargo'))
    oficina = models.ForeignKey(
        Oficinas, null=False, blank=False, on_delete=models.CASCADE)
    vacante = models.IntegerField(
        null=False, blank=False, verbose_name=_('Nro. de Vacantes'))
    descripcion_cargo = models.TextField(
        null=False, blank=False, verbose_name=_('Descripción del Cargo'))

    def __str__(self):
        return self.nombre_cargo

    class Meta:
        db_table = 'cargos_oportunidad_empleo'
        verbose_name = _('Oportunidad de Empleo')
        verbose_name_plural = _('Oportunidades de Empleos')