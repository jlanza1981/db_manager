from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.crmFollows import Seguimientos
from infrastructure.models.information import Informacion
from infrastructure.models.institution import Institucion
from infrastructure.models.onlineRegistrationForm import PlanillaInscripcionEnLinea
from infrastructure.models.quotations import Cotizaciones
from infrastructure.models.crmQuotationsExternal import CotizacionesExternas
from infrastructure.models.users import Usuarios


class AuditoriaAsesores(Modelo):
    asesor       = models.ForeignKey(Usuarios, null=False,on_delete=models.PROTECT, related_name="auditoria_asesor")
    estudiante   = models.ForeignKey(Usuarios, null=False, on_delete=models.PROTECT, related_name="auditoria_estudiante")
    descripcion  = models.TextField(verbose_name=_('Descripcion'), null=True, blank=True)
    archivo      = models.CharField(max_length=500, null=True, blank=True)
    externa      = models.BooleanField(default=False)
    institucion  = models.ForeignKey(Institucion, null=True, blank=True, on_delete=models.PROTECT, related_name="auditoria_institucion")
    monto        = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0, verbose_name=_('Monto de la Cotización Externa'))
    cotizaciones = models.ManyToManyField(Cotizaciones)
    cotizaciones_externas = models.ManyToManyField(CotizacionesExternas)
    seguimientos = models.ManyToManyField(Seguimientos)
    planillas    = models.ManyToManyField(PlanillaInscripcionEnLinea)
    nuevos_lead  = models.ManyToManyField(Informacion)
    created_at   = models.DateField(auto_now_add=True, editable=False, verbose_name=_('Fecha de Creación'))
    updated_at   = models.DateTimeField(auto_now=True, editable=False, verbose_name=_('Fecha de Actualización'))

    class Meta:
        db_table = 'auditoria_asesores'
        verbose_name = _('Auditoria al Asesor')
        verbose_name_plural = _('Auditoria a los Asesores')