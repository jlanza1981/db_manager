from django.db import models
from django.utils.translation import gettext_lazy as _

from core.models import BaseModel

class FormInput(BaseModel):
    nombre = models.CharField(max_length=50)
    tipo_dato = models.CharField(max_length=50)

    class Meta:
        db_table = 'planilla_inputs'
        verbose_name = _('Input')
        verbose_name_plural = _('Inputs')

class InstitutionForm(BaseModel):
    nombre = models.CharField(max_length=150)
    archivo = models.FilePathField(path='.')
    institucion = models.ForeignKey('institutions.Institution', on_delete=models.PROTECT, related_name='institution_form_forms')
    inputs = models.ManyToManyField('inscriptions.FormInput')

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'planilla_institucion'
        verbose_name = _('Planilla Institución')
        verbose_name_plural = _('Planillas Institución')

class InstitutionFormOpportunity(BaseModel):
    planilla = models.ForeignKey('inscriptions.InstitutionForm', on_delete=models.PROTECT, related_name='institution_form_opportunities_forms')
    oportunidad = models.ForeignKey('crm.Opportunity', on_delete=models.PROTECT, related_name='institution_form_opportunities_opportunity')
    value = models.ManyToManyField('inscriptions.FormInput', through='inscriptions.InstitutionFormOpportunityValue', through_fields=('formulario_oportunidad', 'entrada'))
    archivo_pdf = models.FileField(max_length=200, default='')

    class Meta:
        db_table = 'planilla_institucion_oportunidad'
        verbose_name = _('Planilla Institución Oportunidad')
        verbose_name_plural = _('Planillas Institución Oportunidad')

class InstitutionFormOpportunityValue(BaseModel):
    planilla = models.ForeignKey('inscriptions.InstitutionFormOpportunity', related_name='values', on_delete=models.CASCADE)
    input = models.ForeignKey('inscriptions.FormInput', related_name='values', on_delete=models.CASCADE)
    value = models.CharField(max_length=250, blank=True, null=True)

    class Meta:
        db_table = 'planilla_institucion_oportunidad_value'
        verbose_name = _('Valor Planilla Oportunidad')
        verbose_name_plural = _('Valores Planilla Oportunidad')

class EnrollmentTemplate(BaseModel):
    institucion = models.ForeignKey('institutions.Institution', on_delete=models.PROTECT, related_name='enrollment_template_institution')
    archivo = models.CharField(max_length=200)

    class Meta:
        db_table = 'plantilla_inscripcion'
        managed = False
        verbose_name = _('Plantilla Inscripción')
        verbose_name_plural = _('Plantillas Inscripción')