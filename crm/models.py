from django.db import models
from django.utils.translation import gettext_lazy as _

from core.models import BaseModel
from share.path_and_rename import path_and_rename

from share.choices.crm import STATUS_OPPORTUNITY_CHOICE, PAYMENT_STATUS_RECORDS_CHOICE, PROGRAM_TYPE_CHOICE, \
    PAYMENT_METHOD_CHOICE, TRAVEL_DOCUMENT_STATUS_CHOICE, \
    TYPE_TRAVEL_DOCUMENT_CHOICE, FOLLOW_TYPE_CHOICES


def immigration_support_upload_to(instance, filename):
    return path_and_rename('immigration_support', filename)

def admission_letter_upload_to(instance, filename):
    return path_and_rename('carta_admision', filename)

class Opportunity(BaseModel):
    asesor = models.ForeignKey('core.User', null=True, related_name='opportunity_advisor', on_delete=models.PROTECT)
    estudiante = models.ForeignKey('core.User', related_name='opportunity_student', on_delete=models.PROTECT)
    informacion = models.ForeignKey('appointments.Information', null=True, related_name='opportunity_information', on_delete=models.PROTECT)
    citas = models.ManyToManyField('appointments.Appointment')
    cotizaciones = models.ManyToManyField('quotations.Quotation')
    planillas_en_linea = models.ManyToManyField('payment_orders.OnlineRegistrationForm')
    probabilidad = models.ForeignKey('AssignmentProbability', null=True, on_delete=models.SET_NULL)
    documentos_viaje = models.ManyToManyField('TravelDocument')
    oficina = models.ForeignKey('core.Offices', null=True, on_delete=models.PROTECT)
    estatus = models.CharField(max_length=1, choices=STATUS_OPPORTUNITY_CHOICE, default='P')
    visto = models.BooleanField(default=False)

    class Meta:
        db_table = 'oportunidades'
        verbose_name = _('Oportunidad')
        verbose_name_plural = _('Oportunidades')
        permissions = [
            ("view_reassign", "Can view Reasignar"),
            ("view_closed_opportunities", "Can view Oportunidades Cerradas"),
        ]

class IncompleteStudent(BaseModel):
    usuario = models.OneToOneField('core.User', db_index=True, unique=True, on_delete=models.PROTECT, related_name='incomplete_student')
    asesor = models.ForeignKey('core.User', null=True, blank=True, related_name='incomplete_student_advisor', on_delete=models.PROTECT)
    oficina = models.ForeignKey('core.Offices', null=True, on_delete=models.SET_NULL)
    oportunidad = models.ForeignKey('Opportunity', null=True, blank=True, related_name='incomplete_student_opportunity', on_delete=models.PROTECT)
    visto = models.BooleanField(default=False)
    activo = models.BooleanField(default=True)

    class Meta:
        db_table = 'usuario_estudiante_crm'
        verbose_name = _('Estudiante Incompleto')
        verbose_name_plural = _('Estudiantes Incompletos')

class OpportunityStatusCycle(BaseModel):
    opportunity = models.ForeignKey('Opportunity', on_delete=models.PROTECT, related_name='cycle_opportunity')
    student = models.ForeignKey('core.User', on_delete=models.PROTECT, related_name='cycle_student')
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = 'oportunidad_estatus_historial_ciclo'
        verbose_name = _('Ciclo de Estatu Historial de la Oportunidad')
        verbose_name_plural = _('Ciclos de Estatus Historial de Oportunidades')

class OpportunityStatusHistory(BaseModel):
    status_line = models.ForeignKey('OpportunityStatusCycle', blank=True, null=True, on_delete=models.PROTECT, related_name='cycle_history')
    opportunity = models.ForeignKey('Opportunity', blank=True, null=True, related_name='status_history_opportunity', on_delete=models.PROTECT)
    student = models.ForeignKey('core.User', related_name='status_history_student', on_delete=models.PROTECT, default=None)
    previous_status = models.ForeignKey('FollowType', blank=True, null=True, default=None, related_name='status_history_previous_status', on_delete=models.SET_NULL)
    new_status = models.ForeignKey('FollowType', related_name='status_history_new_status', on_delete=models.PROTECT)
    changed_by = models.ForeignKey('core.User', on_delete=models.PROTECT, related_name='status_history_changed_by')

    class Meta:
        db_table = 'oportunidad_estatus_historial'
        verbose_name = _('Historial de estatus de la Oportunidad')
        verbose_name_plural = _('Historial de estatus de Oportunidades')


class OpportunityVisaProcessStatus(BaseModel):
    oportunidad_estatus_historial = models.ForeignKey('OpportunityStatusHistory', related_name='visa_process_status_history', on_delete=models.PROTECT)
    requires_visa_process = models.BooleanField(default=False, verbose_name=_('¿Requiere Proceso de Visa?'))
    immigration_support = models.FileField(upload_to=immigration_support_upload_to, verbose_name=_('Adjuntar documento'), null=True,  blank=True)

    class Meta:
        db_table = 'oportunidad_estatus_historial_proceso_visa'
        verbose_name = _('Historial de estatus proceso de visa')
        verbose_name_plural = _('Historial de estatus procesos de visa')

class OpportunityStatusLCRegistration(BaseModel):
    oportunidad_estatus_historial = models.ForeignKey('OpportunityStatusHistory', related_name='lc_registration_status_history', on_delete=models.PROTECT)
    escuela = models.ForeignKey('institutions.Institution', null=True, blank=True, related_name='lc_registration_school', on_delete=models.PROTECT)
    tiene_registro_lc = models.BooleanField(default=False, verbose_name=_('¿Tienes registro LC?'))
    is_family_group = models.BooleanField(default=False, verbose_name=_('¿Es Grupo Familiar?'))
    planilla = models.ForeignKey('payment_orders.OnlineRegistrationForm', null=True, blank=True, related_name='lc_registration_form_online', on_delete=models.PROTECT)
    fecha_pago = models.DateField(verbose_name=_('Fecha de Pago'), null=True, blank=True)
    numero_orden = models.CharField(max_length=255, verbose_name=_('Número de Orden'), null=True, blank=True)
    nombre_pagador = models.CharField(max_length=255, verbose_name=_('Nombre del Pagador'), null=True, blank=True)
    monto_pagado = models.DecimalField(max_digits=10, decimal_places=2, verbose_name=_('Monto Pagado'), null=True, blank=True)
    status_pago = models.CharField(max_length=30, choices=PAYMENT_STATUS_RECORDS_CHOICE, default='P', verbose_name=_('Estatus para el pago'))
    moneda = models.CharField(max_length=4, verbose_name=_('Moneda'), default='USD')

    class Meta:
        db_table = 'oportunidad_estatus_historial_registro_lc'
        verbose_name = _('Registro LC Historial de estatus')
        verbose_name_plural = _('Registros LC Historial de estatus')

class OpportunityStatusInstitutionRegistration(BaseModel):
    oportunidad_estatus_historial = models.ForeignKey('OpportunityStatusHistory', related_name='institution_registration_status_history', on_delete=models.PROTECT)
    escuela = models.ForeignKey('institutions.Institution', related_name='institution_registration_school', on_delete=models.PROTECT, null=True, blank=True)
    planilla = models.ForeignKey('payment_orders.OnlineRegistrationForm', related_name='institution_registration_form_online', null=True, blank=True, on_delete=models.PROTECT)
    cotizacion = models.ForeignKey('quotations.Quotation', related_name='institution_registration_quotation', null=True, blank=True, on_delete=models.PROTECT)
    tipo_programa = models.CharField(max_length=255, choices=PROGRAM_TYPE_CHOICE, null=True, blank=True, verbose_name=_('Tipo de programa'))
    metodo = models.CharField(max_length=30, choices=PAYMENT_METHOD_CHOICE, null=True, blank=True, verbose_name=_('Método'))
    semanas = models.PositiveIntegerField(null=True, blank=True, verbose_name=_('Semanas'))
    monto_matricula = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name=_('Matrícula'))
    fecha_registro_escuela = models.DateField(null=True, blank=True, verbose_name=_('Fecha de registro Escuela'))
    fecha_inicio = models.DateField(null=True, blank=True, verbose_name=_('Fecha de inicio del programa'))
    carta_admision = models.FileField(upload_to=admission_letter_upload_to, verbose_name=_('Adjuntar documento'), null=True, blank=True)
    status_pago = models.CharField(max_length=30, choices=PAYMENT_STATUS_RECORDS_CHOICE, default='P', verbose_name=_('Estatus para el pago'))
    tiene_registro_escuela = models.BooleanField(default=False, verbose_name=_('¿Tiene registro Escuela?'))
    is_extension = models.BooleanField(default=False, verbose_name=_('¿Es Extension?'))

    class Meta:
        db_table = 'oportunidad_estatus_historial_registro_escuela'
        verbose_name = _('Registro Institución Historial de estatus')
        verbose_name_plural = _('Registros Institución Historial de estatus')

class FollowType(BaseModel):
    nombre = models.CharField(max_length=150)
    tipo = models.CharField(max_length=1, choices=FOLLOW_TYPE_CHOICES, default='S')
    code = models.CharField(max_length=3, unique=True)
    posicion = models.PositiveSmallIntegerField(default=0)

    class Meta:
        db_table = 'tipo_seguimiento'
        verbose_name = _('Tipo Seguimiento')
        verbose_name_plural = _('Tipos de Seguimiento')

class FollowUp(BaseModel):
    oportunidad = models.ForeignKey('Opportunity', related_name='followups_opportunity', null=True, on_delete=models.PROTECT)
    estudiante_incompleto = models.ForeignKey('IncompleteStudent', related_name='followups_incomplete_student', null=True, on_delete=models.PROTECT)
    usuario = models.ForeignKey('core.User', null=True, blank=True, related_name='followups_user', on_delete=models.PROTECT)
    asesor = models.ForeignKey('core.User', on_delete=models.PROTECT, null=True, related_name='followups_advisor')
    tipo = models.ForeignKey('FollowType', on_delete=models.PROTECT, null=True, related_name='followups_followup_type')
    descripcion = models.CharField(max_length=500, default='')

    class Meta:
        db_table = 'seguimientos'
        verbose_name = _('Seguimiento')
        verbose_name_plural = _('Seguimientos')

class TravelDocument(BaseModel):
    oportunidad = models.ForeignKey('Opportunity', on_delete=models.CASCADE)
    class Meta:
        db_table = 'documentos_viaje_crm'
        verbose_name = _('Documento de viaje de la oportunidad')
        verbose_name_plural = _('Documentos de viaje de la oportunidad')

class TravelDocumentDetail(BaseModel):

    documento_viaje = models.ForeignKey('TravelDocument', related_name='details', on_delete=models.CASCADE)
    nombre = models.CharField(max_length=50)
    archivo = models.FileField(max_length=200, upload_to='crm_documentos_viaje')
    estatus = models.CharField(max_length=1, choices=TRAVEL_DOCUMENT_STATUS_CHOICE, default='')
    tipo = models.CharField(max_length=1, choices=TYPE_TRAVEL_DOCUMENT_CHOICE, default='E')

    class Meta:
        db_table = 'documentos_viaje_detalle_crm'
        verbose_name = _('Detalle documento de viaje de la oportunidad')
        verbose_name_plural = _('Detalles documentos de viaje de la oportunidad')

class AssignmentProbability(BaseModel):
    nombre = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'probabilidad'
        verbose_name = _('Probabilidad de Asignación')
        verbose_name_plural = _('Probabilidades de Asignación')

class AdvisorAudit(BaseModel):
    asesor = models.ForeignKey('core.User', related_name='advisor_audit_advisor', on_delete=models.PROTECT)
    estudiante = models.ForeignKey('core.User', related_name='advisor_audit_student', on_delete=models.PROTECT)
    descripcion = models.TextField(null=True, blank=True)
    archivo = models.CharField(max_length=500, null=True, blank=True)
    externa = models.BooleanField(default=False)
    institucion = models.ForeignKey('institutions.Institution', null=True, blank=True, on_delete=models.PROTECT, related_name='advisor_audit_institution')
    monto = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0)
    cotizaciones = models.ManyToManyField('quotations.Quotation')
    cotizaciones_externas = models.ManyToManyField('quotations.ExternalQuotation')
    seguimientos = models.ManyToManyField('FollowUp')
    planillas = models.ManyToManyField('payment_orders.OnlineRegistrationForm')
    nuevos_leads = models.ManyToManyField('appointments.Information')

    class Meta:
        db_table = 'auditoria_asesores'
        verbose_name = _('Auditoría Asesor')
        verbose_name_plural = _('Auditorías Asesores')

class AdvisorUser(BaseModel):
    usuario = models.OneToOneField('core.User', null=True, blank=True, on_delete=models.CASCADE, related_name='advisor_user')

    class Meta:
        db_table = 'asesores_crm'
        verbose_name = _('Asesor CRM')
        verbose_name_plural = _('Asesores CRM')

class ReassignmentHistory(BaseModel):
    asesor = models.ForeignKey('core.User', null=True, related_name='reassignment_advisor', on_delete=models.PROTECT)
    estudiante = models.ForeignKey('core.User', null=True, related_name='reassignment_student', on_delete=models.PROTECT)
    fecha_reasignacion = models.DateTimeField(auto_now_add=True)
    oficina = models.ForeignKey('core.Offices', null=True, on_delete=models.SET_NULL)

    class Meta:
        db_table = 'historial_reasignacion'
        verbose_name = _('Historial Reasignación del estudiante')
        verbose_name_plural = _('Historial Reasignaciones del estudiante')