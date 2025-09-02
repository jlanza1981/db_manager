from django.db import models
from django.utils.translation import gettext_lazy as _
from core.models import BaseModel
from share.choices.choices import ACADEMIC_LEVELS_CHOICES, ENGLISH_LEVELS_CHOICES, ACHIEVED_CHOICES, \
    OPTIONS_CARD_CHOICES, PAY_STUDY_CHOICES, BUDGET_STUDIES_CHOICES, CONTACT_METHOD_CHOICES, OCCUPATIONS
from share.choices.core import VISA_CHOICES
from share.choices.finance import CHOICES_CARD


class UserAcademicInfo(BaseModel):
    nivel_academico = models.CharField(max_length=80, null=True, blank=True, choices=ACADEMIC_LEVELS_CHOICES, verbose_name=_('Nivel académico'))
    estatus_nivel_academico = models.CharField(max_length=20, default="", null=True, blank=True, choices=ACHIEVED_CHOICES, verbose_name=_('Estatus del Nivel académico'))
    titulo = models.CharField(max_length=80, null=True, blank=True, verbose_name=_('Título obtenido'))
    nivel_ingles = models.CharField(max_length=5, default="", null=True, blank=True, choices=ENGLISH_LEVELS_CHOICES, verbose_name=_('Nivel de ingles'))
    estudio_extranjero = models.BooleanField(default=False, verbose_name=_('¿Ha estudiado en el extranjero?'))
    donde_estudio_extranjero = models.ManyToManyField('geography.Countries', verbose_name=_('¿En donde estudio en el extranjero?'), blank=True)
    donde_texto = models.CharField(max_length=100, default="", null=True, blank=True, verbose_name=_('¿En donde estudio en el extranjero?'))
    usuario = models.ForeignKey('core.User', null=True, blank=True, default=0, on_delete=models.PROTECT, verbose_name=_('Usuario'), related_name='academic_info_user')
    id_nivel_academico = models.ForeignKey('careers.AcademicLevel', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('ID Nivel académico'), related_name='academic_info_academic_level')

    class Meta:
        db_table = 'usuario_academico'
        verbose_name = _('Información Académica del Usuario')
        verbose_name_plural = _('Informaciones Académicas del Usuario')

class UserOccupation(BaseModel):
    ocupacion = models.CharField(max_length=1, null=True, blank=True, choices=OCCUPATIONS, verbose_name=_('Ocupación actual'))
    donde = models.CharField(max_length=80, null=True, blank=True, verbose_name=_('¿Donde?'))
    usuario = models.ForeignKey('core.User', null=True, blank=True, default=0, on_delete=models.PROTECT, verbose_name=_('Usuario'), related_name='occupation_user')
    id_ocupacion = models.ForeignKey('careers.Occupation', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('ID Ocupación'), related_name='occupation_occupation')

    class Meta:
        db_table = 'usuario_ocupacion'
        verbose_name = _('Información de Ocupación del Usuario')
        verbose_name_plural = _('Informaciones de Ocupación del Usuario')

class UserFinancialInformation(BaseModel):
    usuario = models.ForeignKey('core.User', null=True, blank=True, default=None, on_delete=models.PROTECT, verbose_name=_('Usuario'), related_name='financial_info_user')
    visa = models.CharField(max_length=2, null=True, blank=True, default='', choices=VISA_CHOICES, verbose_name=_('Do you have a valid visa?'))
    tarjeta_credito = models.CharField(max_length=2, null=True, blank=True, default='', choices=CHOICES_CARD, verbose_name=_('Do you have an international credit card?'))
    opciones_tarjeta_credito = models.CharField(max_length=100, null=True, blank=True, default='', choices=OPTIONS_CARD_CHOICES, verbose_name=_('Which?'))
    pagar_estudios = models.CharField(max_length=150, null=True, blank=True, default='', choices=PAY_STUDY_CHOICES, verbose_name=_('How will you pay for your studies?'))
    presupuesto_estudios = models.CharField(max_length=255, null=True, blank=True, default='', choices=BUDGET_STUDIES_CHOICES, verbose_name=_('Which budget fits your possibilities?'))
    horario_contacto = models.CharField(max_length=200, null=True, blank=True, default='', choices=CONTACT_METHOD_CHOICES, verbose_name=_('Preferred contact method'))
    id_pagar_estudios = models.ForeignKey('finance.PayStudies', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('ID How will you pay for your studies?'), related_name='financial_info_pay_studies')
    id_presupuesto_estudios = models.ForeignKey('finance.Budget', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('ID Which budget fits your possibilities?'), related_name='financial_info_budget')
    id_horario_contacto = models.ForeignKey('catalog.ContactSchedule', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('ID Preferred contact method'), related_name='financial_info_contact_schedule')

    class Meta:
        db_table = 'usuario_informacion_finaciera'
        verbose_name = _('Información Financiera del Usuario')
        verbose_name_plural = _('Informaciones Financieras del Usuario')

class LanguageExamNotes(BaseModel):
    usuario = models.ForeignKey('core.User', null=True, blank=True, default=0, on_delete=models.PROTECT, verbose_name=_('Usuario'), related_name='language_exam_notes_user')
    reading = models.DecimalField(max_digits=10, decimal_places=1, default=0.0, verbose_name=_('Reading'))
    listening = models.DecimalField(max_digits=10, decimal_places=1, default=0.0, verbose_name=_('Listening'))
    speaking = models.DecimalField(max_digits=10, decimal_places=1, default=0.0, verbose_name=_('Speaking'))
    writing = models.DecimalField(max_digits=10, decimal_places=1, default=0.0, verbose_name=_('Writing'))

    class Meta:
        db_table = 'notas_examen_idiomas'
        verbose_name = _('Nota Examen de Idiomas del Usuario')
        verbose_name_plural = _('Notas Examen de Idiomas del Usuario')