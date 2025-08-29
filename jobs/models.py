from django.db import models
from django.utils.translation import gettext_lazy as _
from core.models import SoftDeletionModel, BaseModel
from share.pathAndRename import path_and_rename


# NOTA: managed=False para no alterar tablas existentes; solo se renombra la clase.
class EmploymentOpportunity(SoftDeletionModel):
    descripcion = models.TextField(null=False, blank=False, verbose_name=_('Descripción para la Vista'))
    class Meta:
        db_table = 'oportunidad_empleo'
        managed = False
        verbose_name = _('Oportunidad de Empleo')
        verbose_name_plural = _('Oportunidades de Empleo')
    def __str__(self):
        return self.descripcion

class EmploymentOpportunityPosition(BaseModel):
    nombre_cargo = models.CharField(max_length=100, null=False, blank=False, verbose_name=_('Cargo'))
    oficina = models.ForeignKey('infrastructure.Oficinas', null=False, blank=False, on_delete=models.CASCADE)
    vacante = models.IntegerField(null=False, blank=False, verbose_name=_('Nro. de Vacantes'))
    descripcion_cargo = models.TextField(null=False, blank=False, verbose_name=_('Descripción del Cargo'))
    class Meta:
        db_table = 'cargos_oportunidad_empleo'
        managed = False
        verbose_name = _('Oportunidad de Empleo (Cargo)')
        verbose_name_plural = _('Oportunidades de Empleo (Cargos)')
    def __str__(self):
        return self.nombre_cargo
GENERO_CHOICES = (
    ('m', _('Masculino')),
    ('f', _('Femenino')),
)
ESTATUS_CHOICES = (
    ('P', _('Pendiente')),
    ('A', _('Aprobado')),
    ('R', _('Reprobado')),
    ('I', _('Inactivo'))
)


class JobOpportunityCandidates(BaseModel):
    def rename_foto(self, filename):
        return path_and_rename("oportunidad_empleo_postulados", filename)

    nombre = models.CharField(
        max_length=100, null=False, blank=False, verbose_name=_('Nombre'))
    apellido = models.CharField(
        max_length=100, null=False, blank=False, verbose_name=_('Apellido'))
    fecha_nacimiento = models.DateField(
        null=True, blank=True, verbose_name=_('Fecha de Nacimiento'))
    genero = models.CharField(
        choices=GENERO_CHOICES,
        max_length=1,
        null=True,
        blank=True,
        verbose_name=_('Género'))
    estatus = models.CharField(
        choices=ESTATUS_CHOICES,
        default='P',
        max_length=1,
        null=True,
        blank=True,
        verbose_name=_('Estatus'))
    telefono = models.CharField(
        max_length=20, null=False, blank=False, verbose_name=_('Teléfono'))
    email = models.EmailField(
        max_length=80,
        null=False,
        blank=False,
        db_index=True,
        ## para que se puedan postular a mas de un cargo
        #unique=True,
        verbose_name=_('Correo'))
    descripcion = models.TextField(
        null=False, blank=False, verbose_name=_('Descripción'))
    direccion = models.TextField(
        null=False, blank=False, verbose_name=_('Direccion'))
    curriculum = models.FileField(
        max_length=200,
        null=True,
        blank=True,
        upload_to=rename_foto,
        verbose_name=_('PDF'))
    pais = models.ForeignKey(
        'geography.Countries', null=False, blank=False, on_delete=models.PROTECT)
    ciudad = models.ForeignKey('geography.Cities', on_delete=models.PROTECT)
    enterarse = models.ForeignKey(
        'marketing.FindOut', null=False, blank=False, on_delete=models.PROTECT)
    cargo = models.ForeignKey(
        'jobs.EmploymentOpportunityPosition',
        null=False,
        blank=False,
        on_delete=models.PROTECT)
    respondido = models.BooleanField(
        blank=True, default=False, verbose_name=_('Respondido'))

    def __str__(self):
        return self.descripcion


    class Meta:
        db_table = 'oportunidad_empleo_postulados'
        verbose_name = _('Oportunidad de Empleo Postulados')
        verbose_name_plural = _('Oportunidades de Empleos Postulados')

# Proxies legacy con nombres originales en español
class OportunidadEmpleoPostulados(JobOpportunityCandidates):
    class Meta:
        proxy = True
        verbose_name = _('Oportunidad de Empleo Postulados (legacy)')
        verbose_name_plural = _('Oportunidades de Empleos Postulados (legacy)')

class OportunidadEmpleo(EmploymentOpportunity):
    class Meta:
        proxy = True
        verbose_name = _('Oportunidad de Empleo (legacy)')
        verbose_name_plural = _('Oportunidades de Empleo (legacy)')
class CargosOportunidadEmpleo(EmploymentOpportunityPosition):
    class Meta:
        proxy = True
        verbose_name = _('Cargo Oportunidad Empleo (legacy)')
        verbose_name_plural = _('Cargos Oportunidad Empleo (legacy)')

__all__ = [
    'EmploymentOpportunity','EmploymentOpportunityPosition',
    'OportunidadEmpleo','CargosOportunidadEmpleo'
]

