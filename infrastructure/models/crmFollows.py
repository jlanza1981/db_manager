from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.crmOpportunities import Oportunidades
from infrastructure.models.crmStudentsIncomplete import UsuariosEstudianteCrm
from infrastructure.models.crmTypeFollows import TipoSeguimientos
from infrastructure.models.users import Usuarios

TIPO_CHOICE = (
    ('E', 'Esperando Respuesta'),
    ('C', 'Cita Agendada'),
    ('M', 'Email Enviado'),
    ('R', 'Reasignado')
)
class Seguimientos(Modelo):

    oportunidad = models.ForeignKey(Oportunidades, related_name='seguimientos', null=True, on_delete=models.PROTECT)
    estudiante_incompleto = models.ForeignKey(UsuariosEstudianteCrm, related_name='estudiante_incompleto', null=True, on_delete=models.PROTECT)
    usuario = models.ForeignKey(Usuarios, null=True, blank=True,  related_name="usuario_seguimiento", on_delete=models.PROTECT)
    asesor = models.ForeignKey(Usuarios, on_delete=models.PROTECT, default=None, null=True)
    tipo = models.ForeignKey(TipoSeguimientos, on_delete=models.PROTECT, default=None, null=True)
    descripcion = models.CharField(max_length=500, default='')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'seguimientos'
        verbose_name = _('Seguimiento')
        verbose_name_plural = _('Seguimientos')