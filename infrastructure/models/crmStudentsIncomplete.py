from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.crmOpportunities import Oportunidades
from infrastructure.models.offices import Oficinas
from infrastructure.models.users import Usuarios


class UsuariosEstudianteCrm(Modelo):
    usuario = models.OneToOneField(Usuarios, db_index=True, unique=True, null=False, blank=False, related_name="usuario_estudiante", on_delete=models.PROTECT)
    asesor = models.ForeignKey(Usuarios, null=True, blank=True, related_name="usuario_estudiante_asesor", on_delete=models.PROTECT)
    oficina = models.ForeignKey(Oficinas, null=True, on_delete=models.SET_NULL)
    oportunidad = models.ForeignKey(Oportunidades, null=True, blank=True, related_name="usuario_estudiante_oportunidad_asesor", on_delete=models.PROTECT)
    visto = models.BooleanField(default=False, verbose_name="Visto")
    activo = models.BooleanField(default=True, verbose_name="Activo")
    created_at = models.DateTimeField(auto_now_add=True, editable=False, verbose_name=_('Fecha de Creación'))
    updated_at = models.DateTimeField(auto_now=True, editable=False, verbose_name=_('Fecha de Actualización'))
    class Meta:
        db_table = 'usuario_estudiante_crm'
        verbose_name = _('Estudiante Incompleto')
        verbose_name_plural = _('Estudiantes Incompletos')