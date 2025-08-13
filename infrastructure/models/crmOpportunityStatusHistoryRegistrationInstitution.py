from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.helpers.pathAndRename import path_and_rename
from infrastructure.models.institution import  Institucion
from infrastructure.models.baseModel import Modelo
from infrastructure.models.crmOpportunityStatusHistory import OpportunityStatusHistory
from  infrastructure.models.quotations import Cotizaciones
from infrastructure.models.onlineRegistrationForm import PlanillaInscripcionEnLinea

TIPO_PROGRAMA_CHOICE = (
    ('Bachelor Degree (4y)', 'Bachelor Degree (4y)'),
    ('Degree (3y)', 'Degree (3y)'),
    ('Diploma (2y)', 'Diploma (2y)'),
    ('High School', 'High School'),
    ('Language Program', 'Language Program'),
    ('Maestría', 'Maestría'),
    ('Post Graduate Certificate (1y)', 'Post Graduate Certificate (1y)'),
    ('Postgraduate Certificate (2Y)', 'Postgraduate Certificate (2Y)'),
    ('Summer Camp', 'Summer Camp'),
    ('No Asignado', 'No Asignado'),
)
METODO_CHOICE = (
    ('Directo', 'Directo'),
    ('Applyboard', 'Applyboard'),
    ('Canadian Edge', 'Canadian Edge'),
)
ESTUTAS_REGISTRO_CHOICE = (
        ('P', 'PENDIETE'),
        ('L', 'VENTA CERRADA'),
        ('C', 'VENTA CANCELADA'),
)
class OpportunityStatusHistoryRegistrationInstitution(Modelo):

    def rename_documento(self, filename):
        return path_and_rename("carta_admision", filename)

    oportunidad_estatus_historial = models.ForeignKey(OpportunityStatusHistory, related_name='registros_escuela', on_delete=models.PROTECT)
    escuela =models.ForeignKey(Institucion, related_name='registros_escuela_escuela', on_delete=models.PROTECT, null=True, blank=True)
    planilla = models.ForeignKey(PlanillaInscripcionEnLinea, related_name='registros_escuela_planilla', null=True, blank=True, on_delete=models.PROTECT)
    cotizacion = models.ForeignKey(Cotizaciones, related_name='registros_escuela_cotizacion', null=True, blank=True, on_delete=models.PROTECT)
    tipo_programa = models.CharField(max_length=255, choices=TIPO_PROGRAMA_CHOICE, verbose_name=_('Tipo de programa'), null=True, blank=True)
    metodo = models.CharField(max_length=30, choices=METODO_CHOICE, verbose_name=_('Método'), null=True, blank=True)
    semanas = models.PositiveIntegerField(verbose_name=_('Semanas'), null=True, blank=True)
    monto_matricula = models.DecimalField(max_digits=10, decimal_places=2, verbose_name=_('Matrícula'), null=True, blank=True)
    fecha_registro_escuela = models.DateField(verbose_name=_('Fecha de registro Escuela'), null=True, blank=True)
    fecha_inicio = models.DateField(verbose_name=_('Fecha de inicio del programa'), null=True, blank=True)
    carta_admision = models.FileField(upload_to=rename_documento, verbose_name=_('Adjuntar documento'), null=True, blank=True)
    status_pago = models.CharField(max_length=30, choices=ESTUTAS_REGISTRO_CHOICE, default='P', verbose_name=_('Estatus para el pago'))
    tiene_registro_escuela = models.BooleanField(default=False, verbose_name=_('¿Tiene registro Escuela?'))
    is_extension = models.BooleanField(default=False, verbose_name=_('¿Es Extension?'))

    class Meta:
        db_table = 'oportunidad_estatus_historial_registro_escuela'
        verbose_name = _('Registro de Escuela Estatu Historial')
        verbose_name_plural = _('Registros de Escuelas Estatus Historial')

