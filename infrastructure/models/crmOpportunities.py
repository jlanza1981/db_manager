from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.crmAssignmentProbability import Probabilidad
from infrastructure.models.dating import Citas
from infrastructure.models.information import Informacion
from infrastructure.models.offices import Oficinas
from infrastructure.models.onlineRegistrationForm import PlanillaInscripcionEnLinea
from infrastructure.models.quotations import Cotizaciones
from infrastructure.models.users import Usuarios
from infrastructure.models.travelDocuments import DocumentosViaje

ESTADOS = (
    ('P', _('Oportunidad')),
    ('O', _('Prospecto')),
    ('T', _('Tramite')),
    ('C', _('Concretado')),
    ('R', _('Cerrada')),
)
class Oportunidades(Modelo):
    asesor = models.ForeignKey(Usuarios, null=True, related_name='oportunidad_asesor', on_delete=models.PROTECT)
    estudiante = models.ForeignKey(Usuarios, null=True, related_name='oportunidad_estudiante', on_delete=models.PROTECT)
    informacion = models.ForeignKey(
        Informacion, null=True, related_name='oportunidad_informacion', on_delete=models.PROTECT)
    citas = models.ManyToManyField(
        Citas)
    cotizaciones = models.ManyToManyField(
        Cotizaciones)
    planillas = models.ManyToManyField(
        PlanillaInscripcionEnLinea)
    probabilidad = models.ForeignKey(Probabilidad, null=True, on_delete=models.SET_NULL)
    documentos = models.ManyToManyField(DocumentosViaje)
    oficina = models.ForeignKey(Oficinas, null=True, on_delete=models.SET_NULL)
    estatus = models.CharField(
        max_length=1, choices=ESTADOS, default='P', verbose_name=_('Estatus'))
    visto = models.BooleanField(default=False, verbose_name="Visto")


    class Meta:
        db_table = 'oportunidades'
        verbose_name = _('Oportunidad')
        verbose_name_plural = _('Oportunidades')