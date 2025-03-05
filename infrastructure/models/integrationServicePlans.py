from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.lcServicesByCountry import ServiciosLcPais
from infrastructure.models.baseModel import Modelo
from infrastructure.models.multimedia import Multimedia

ESTATUS = (
    ('A', _('Activo')),
    ('I', _('Inactivo'))
)

class PlanServicioIntegracion(Modelo):
    servicios_lc_pais = models.ForeignKey(
        ServiciosLcPais,
        blank=False,
        verbose_name=_('Servicio de Integración'),on_delete=models.PROTECT)
    nombre_plan = models.CharField(
        max_length=100,
        null=False,
        blank=False,
        unique=True,
        default="",
        verbose_name=_('Nombre del Plan'))
    numero_plan = models.CharField(
        max_length=20,
        null=True,
        blank=True,
        default="",
        verbose_name=_('Plan Número'))
    descripcion_plan = models.TextField(
        null=False, blank=False, verbose_name=_('Descripción'))
    imagen = models.ForeignKey(
        Multimedia, related_name='integracion_imagen', blank=True, null=True,on_delete=models.SET_NULL)
    catalogo = models.ForeignKey(
        Multimedia, related_name='integracion_catalogo', blank=True, null=True,on_delete=models.SET_NULL)
    estatus = models.CharField(
        max_length=1, choices=ESTATUS, default='A', verbose_name=_('Estatus'))
    publicado = models.BooleanField(
        null=False, blank=False, default=0, verbose_name=_('Publicado'))

    class Meta:
        db_table = 'planes_servicio_integracion'
        verbose_name = _('Plan servicio de integracion')
        verbose_name_plural = _('Planes servicio de integracion')

