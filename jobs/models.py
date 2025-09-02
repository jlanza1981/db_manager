from django.db import models
from django.utils.translation import gettext_lazy as _
from core.models import SoftDeletionModel, BaseModel
from share.choices.choices import GENDER_CHOICES
from share.pathAndRename import path_and_rename

CANDIDATE_STATUS_CHOICES = (
    ('P', _('Pendiente')),
    ('A', _('Aprobado')),
    ('R', _('Reprobado')),
    ('I', _('Inactivo'))
)
def curriculum_upload_to(instance, filename):
    return path_and_rename('oportunidad_empleo_postulados', filename)

class EmploymentOpportunity(SoftDeletionModel):
    descripcion = models.TextField(verbose_name=_('Descripción para la Vista'))

    def __str__(self):
        return self.descripcion

    class Meta:
        db_table = 'oportunidad_empleo'
        verbose_name = _('Oportunidad de Empleo')
        verbose_name_plural = _('Oportunidades de Empleo')


class EmploymentOpportunityPosition(BaseModel):
    nombre_cargo = models.CharField(max_length=100, verbose_name=_('Cargo'))
    oficina = models.ForeignKey('core.Offices', on_delete=models.CASCADE)
    vacante = models.IntegerField(verbose_name=_('Nro. de Vacantes'))
    descripcion_cargo = models.TextField(verbose_name=_('Descripción del Cargo'))

    def __str__(self):
        return self.nombre_cargo

    class Meta:
        db_table = 'cargos_oportunidad_empleo'
        verbose_name = _('Oportunidad de Empleo (Cargo)')
        verbose_name_plural = _('Oportunidades de Empleo (Cargos)')

class JobOpportunityCandidates(BaseModel):

    nombre = models.CharField(max_length=100, verbose_name=_('Nombre'))
    apellido = models.CharField(max_length=100, verbose_name=_('Apellido'))
    fecha_nacimiento = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Nacimiento'))
    genero = models.CharField(choices=GENDER_CHOICES, max_length=1, null=True, blank=True, verbose_name=_('Género'))
    estatus = models.CharField(choices=CANDIDATE_STATUS_CHOICES, default='P', max_length=1, null=True, blank=True, verbose_name=_('Estatus'))
    telefono = models.CharField(max_length=20, verbose_name=_('Teléfono'))
    email = models.EmailField(max_length=80,  db_index=True,  verbose_name=_('Correo'))
    descripcion = models.TextField(verbose_name=_('Descripción'))
    direccion = models.TextField(verbose_name=_('Direccion'))
    curriculum = models.FileField(max_length=200, null=True, blank=True, upload_to=curriculum_upload_to, verbose_name=_('PDF'))
    pais = models.ForeignKey('geography.Countries', on_delete=models.PROTECT, related_name='job_Opportunity_candidates_country')
    ciudad = models.ForeignKey('geography.Cities', on_delete=models.PROTECT, related_name='job_Opportunity_candidates_city')
    enterarse = models.ForeignKey('marketing.FindOut', on_delete=models.PROTECT, related_name='job_Opportunity_candidates_find_out', verbose_name=_('¿Cómo se enteró de la vacante?'))
    cargo = models.ForeignKey('jobs.EmploymentOpportunityPosition', on_delete=models.PROTECT, related_name='job_Opportunity_candidates_position', verbose_name=_('Cargo al que postula'))
    respondido = models.BooleanField(blank=True, default=False, verbose_name=_('Respondido'))

    def __str__(self):
        return self.descripcion

    class Meta:
        db_table = 'oportunidad_empleo_postulados'
        verbose_name = _('Oportunidad de Empleo Postulados')
        verbose_name_plural = _('Oportunidades de Empleos Postulados')