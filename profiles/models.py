from django.db import models
from django.utils.translation import gettext_lazy as _
from core.models import BaseModel

# ===== Profiles domain (legacy tables, managed=False) =====
class UserAcademicInfo(BaseModel):
    NIVELES_ACADEMICOS = (('', _('Seleccione')), (_('SECUNDARIA'), _('BACHILLERATO / PREPARATORIA')),
                          (_('UNIVERSITARIO'), _('LICENCIATURA')),
                          (_('POSTGRADO'), _('POSTGRADO / MAESTRÍA')))
    NIVELES_INGLES = ((_('C1-C2'), _('Avanzado')),
                      (_('B2'), _('Intermedio / Avanzado')),
                      (_('B1'), _('Intermedio')),
                      (_('A2'), _('Principiante / Intermedio')),
                      (_('A1'), _('Principiante')))
    ESTATUS_NIVEL_ACADEMICO = (('', _('Seleccione')), ('Graduado', _('GRADUADO')), ('Estudiando', _('ESTUDIANDO')), ('Otro', _('OTRO')))
    nivel_academico = models.CharField(max_length=80, null=True, blank=True, choices=NIVELES_ACADEMICOS, verbose_name=_('Nivel académico'))
    estatus_nivel_academico = models.CharField(max_length=20, default="", null=True, blank=True, choices=ESTATUS_NIVEL_ACADEMICO, verbose_name=_('Estatus del Nivel académico'))
    titulo = models.CharField(max_length=80, null=True, blank=True, verbose_name=_('Título obtenido'))
    nivel_ingles = models.CharField(max_length=5, default="", null=True, blank=True, choices=NIVELES_INGLES, verbose_name=_('Nivel de ingles'))
    estudio_extranjero = models.BooleanField(default=False, verbose_name=_('¿Ha estudiado en el extranjero?'))
    donde_estudio_extranjero = models.ManyToManyField('geography.Country', verbose_name=_('¿En donde estudio en el extranjero?'), blank=True)
    donde_texto = models.CharField(max_length=100, default="", null=True, blank=True, verbose_name=_('¿En donde estudio en el extranjero?'))
    usuario = models.ForeignKey('core.Usuarios', null=True, blank=True, default=0, on_delete=models.CASCADE)
    id_nivel_academico = models.ForeignKey('careers.AcademicLevel', null=True, blank=True, on_delete=models.SET_NULL)
    class Meta:
        db_table = 'usuario_academico'
        managed = False
        verbose_name = _('User Academic Info')
        verbose_name_plural = _('Users Academic Info')

class UserOccupation(BaseModel):
    OCUPACIONES = (('', _('Seleccione')), ('1', _('Estudiante')), ('2', _('Profesional')), ('3', _('Otro')))
    ocupacion = models.CharField(max_length=1, null=True, blank=True, choices=OCUPACIONES, verbose_name=_('Ocupación actual'))
    donde = models.CharField(max_length=80, null=True, blank=True, verbose_name=_('¿Donde?'))
    usuario = models.ForeignKey('core.Usuarios', null=True, blank=True, default=0, on_delete=models.PROTECT)
    id_ocupacion = models.ForeignKey('careers.Occupation', null=True, blank=True, on_delete=models.SET_NULL)
    class Meta:
        db_table = 'usuario_ocupacion'
        managed = False
        verbose_name = _('User Occupation')
        verbose_name_plural = _('User Occupations')

# Choices reused (import kept local to avoid finance circular imports)
VISA_CHOICES = (
    ('si', _('YES')),
    ('no', _('NO'))
)
CHOICES_CARD = (
    ('', _('Select')),
    ('si', _('YES')),
    ('no', _('NO'))
)
OPTIONS_CARD_CHOICES = (
    ('', _('Select')),
    ('A través de mi representante o familiar', _('Through my representative or family')),
    ('A través de una institución ﬁnanciera o prestamista', _('Through a financial institution or lender')),
    ('Ninguna', _('None')),
    ('Personal', _('Personal'))
)
CONTACT_HOURS = (
    ('', _('Select')),
    ('Email', _('Email')),
    ('Llamada Teléfonica', _('Phone Call')),
    ('Whatsapp', _('Whatsapp'))
)
PAY_STUDY_CHOICES = (
    ('', _('Select')),
    ('Ahorros-Personales', _('Personal savings')),
    ('Apoyo familiar', _('Family support')),
    ('Credito', _('Bank credit'))
)
BUDGET_STUDIES_CHOICES = (
    ('', _('Select')),
    ('Hasta US $7,000.00', _('Up to US $7,000.00')),
    ('Desde US $7,000.00 a US $12,000.00', _('From US $7,000.00 to US $12,000.00')),
    ('Desde US $12,000.00 a US $20,000.00', _('From US $12,000.00 to US $20,000.00')),
    ('Desde US $20,000.00 US $25,000.00', _('From US $20,000.00 to US $25,000.00')),
    ('Desde US $25,000.00 o más', _('From US $25,000.00 or more'))
)
class UserFinancialInformation(BaseModel):
    usuario = models.ForeignKey('core.Usuarios', null=True, blank=True, default=None, on_delete=models.SET_NULL)
    visa = models.CharField(max_length=2, null=True, blank=True, default='', choices=VISA_CHOICES, verbose_name=_('Do you have a valid visa?'))
    tarjeta_credito = models.CharField(max_length=2, null=True, blank=True, default='', choices=CHOICES_CARD, verbose_name=_('Do you have an international credit card?'))
    opciones_tarjeta_credito = models.CharField(max_length=100, null=True, blank=True, default='', choices=OPTIONS_CARD_CHOICES, verbose_name=_('Which?'))
    pagar_estudios = models.CharField(max_length=150, null=True, blank=True, default='', choices=PAY_STUDY_CHOICES, verbose_name=_('How will you pay for your studies?'))
    presupuesto_estudios = models.CharField(max_length=255, null=True, blank=True, default='', choices=BUDGET_STUDIES_CHOICES, verbose_name=_('Which budget fits your possibilities?'))
    horario_contacto = models.CharField(max_length=200, null=True, blank=True, default='', choices=CONTACT_HOURS, verbose_name=_('Preferred contact method'))
    id_pagar_estudios = models.ForeignKey('finance.PayStudies', null=True, blank=True, on_delete=models.SET_NULL)
    id_presupuesto_estudios = models.ForeignKey('finance.Budget', null=True, blank=True, on_delete=models.SET_NULL)
    id_horario_contacto = models.ForeignKey('crm.ContactSchedule', null=True, blank=True, on_delete=models.SET_NULL)
    class Meta:
        db_table = 'usuario_informacion_finaciera'
        managed = False
        verbose_name = _('User Financial Information')
        verbose_name_plural = _('User Financial Informations')
class LanguageExamNotes(BaseModel):

    usuario = models.ForeignKey('core.User', null=True, blank=True, default=0, on_delete=models.CASCADE)
    reading = models.DecimalField(max_digits=10, decimal_places=1, default=0.0, null=False, blank=False,
                                  verbose_name=_('Reading'))
    listening = models.DecimalField(max_digits=10, decimal_places=1, default=0.0, null=False, blank=False,
                                    verbose_name=_('Listening'))
    speaking = models.DecimalField(max_digits=10, decimal_places=1, default=0.0, null=False, blank=False,
                                   verbose_name=_('Speaking'))
    writing = models.DecimalField(max_digits=10, decimal_places=1, default=0.0, null=False, blank=False,
                                  verbose_name=_('Writing'))

    class Meta:
        db_table = 'notas_examen_idiomas'
# Legacy proxies (optional) left to original apps; imports will alias if needed.
__all__ = [
    'UserAcademicInfo','UserOccupation','UserFinancialInformation'
]
