from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo

TIPOS = (
    ('C', _('EduSuperiorCanada')),
    ('S', _('LCSheryl')),
    ('M', _('OnTracktoPR in Montreal')),
    ('V', _('VENTEACANADA')),
    ('F', _('InglésFrancésCanadá')),
    ('E', _('DestinosEstudiayTrabaja')),
    ('R', _('TuInglesDaRisa')),
    ('A', _('GISMA')),
    ('P', _('EmpaqueLC')),
    ('Y', _('YoSoyRafaLC')),
    ('N', _('NC TORONTO(NC2022)'))
)
class PromoCode(Modelo):
	nombre = models.CharField(
		max_length=60, blank=False, null=False, verbose_name=_('Nombre'))
	apellido = models.CharField(
		max_length=60, blank=False, null=False, verbose_name=_('Apellido'))
	correo = models.CharField(
		max_length=60,
		blank=False,
		null=False,
		verbose_name=_('Correo Electrónico'))
	activo = models.BooleanField(default=False)
	tipo = models.CharField(
		max_length=1, blank=False, null=False, choices=TIPOS)
	codigo = models.CharField(
		max_length=15, null=True, blank=True, verbose_name=_('Codigo'))
	codigo_promocional = models.CharField(max_length=15, null=True, blank=True, verbose_name=_('Codigo'))
	nivel_estudio = models.CharField(
		max_length=20, null=True, blank=True, verbose_name=_('Nivel de Estudio'))
	experiencia_laboral = models.CharField(
		max_length=20, null=True, blank=True, verbose_name=_('Experiencia Laboral'))
	telefono_contacto = models.CharField(max_length=20, null=True, blank=True, verbose_name=_('Teléfono del Contacto'))
	fecha_creacion = models.DateTimeField(
		auto_now_add=True, editable=False, verbose_name=_('Fecha de Creación'))

	class Meta:
		db_table = 'promo_code'