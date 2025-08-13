from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.helpers.pathAndRename import path_and_rename
from infrastructure.models.crmOpportunities import Oportunidades
from infrastructure.models.baseModel import Modelo
from infrastructure.models.correlativeLetters import LetrasCorrelativos
from infrastructure.models.institution import Institucion
from infrastructure.models.users import Usuarios

ESTADOS = (
    ('S', _('Asociada')),
    ('R', _('Rechazada')),
    ('P', _('Pendiente')),
    ('C', _('Cerrada'))
)

class CotizacionesExternas(Modelo):
    def rename_foto(self, filename):
        return path_and_rename("cotizaciones_externas", filename)

    estudiante = models.ForeignKey(Usuarios, null=False, on_delete=models.PROTECT, related_name="externa_estudiante")
    asesor = models.ForeignKey(Usuarios, null=False, on_delete=models.PROTECT, related_name="externa_asesor")
    oportunidad = models.ForeignKey(Oportunidades, null=True, on_delete=models.PROTECT, related_name="oportunidad_cotizacion_externa")
    archivo = models.FileField(max_length=200, null=True, blank=True, upload_to=rename_foto, verbose_name=_('Imagen'))
    correlativo = models.ForeignKey(LetrasCorrelativos, null=True, default=4, related_name='correlativo_externa', on_delete=models.CASCADE)
    institucion = models.ForeignKey(Institucion, on_delete=models.PROTECT, null=True)
    monto = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0, verbose_name=_('Monto de la Cotización'))
    programa = models.CharField(max_length=255, null=True, blank=True, verbose_name=_('Programa'))
    precio_semana = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0, verbose_name=_('Precio por Semana'))
    cantidad_semanas = models.IntegerField(blank=True, null=True, default=0, verbose_name=_('Semanas'))
    estatus = models.CharField(max_length=1, choices=ESTADOS, default='P', verbose_name=_('Estatus'))

    class Meta:
        db_table = 'cotizaciones_externas'
        verbose_name = _('Cotizacion externa del estudiante')
        verbose_name_plural = _('Cotizaciones externa del estudiante')