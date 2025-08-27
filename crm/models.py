from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _
import warnings

from catalog.models import Category
from core.models import BaseModel

from marketing.models import Enterarse, PromoCode
from share.pathAndRename import path_and_rename

# helpers upload_to

def immigration_support_upload_to(instance, filename):
    return path_and_rename('immigration_support', filename)

def admission_letter_upload_to(instance, filename):
    return path_and_rename('carta_admision', filename)

# === Choices compartidos para Information y Appointment ===
APPOINTMENT_STATUS_CHOICES = (
    ('', _('Seleccione')),
    ('S', _('Asignado')),
    ('R', _('Rechazado')),
    ('P', _('Pendiente')),
    ('C', _('Cerrado'))
)
CREDENTIAL_CHOICES = (
    (_(''), _('Seleccione')),
    (_('Diplomado de 2 años'), _('Diploma de 2 años')),
    (_('Diploma Avanzado 3 años'), _('Diploma Avanzado 3 años')),
    (_('Licenciaturas'), _(' Licenciaturas')),
    (_('Postgrados y/o Maestrías'), _('Postgrados y/o Maestrías'))
)
CONTACT_METHOD_CHOICES = (
    ('', _('Seleccione')),
    ('Email', _('Email')),
    ('Llamada Teléfonica', _('Llamada Teléfonica')),
    ('Whatsapp', _('Whatsapp'))
)
TRAVEL_PLAN_CHOICES = (
    ('', _('Seleccione')),
    ('Lo antes posible', _('Lo antes posible')),
    ('Antes de un año', _('Antes de un año')),
    ('Después de un año', _('Después de un año')),
    ('No tengo planes específicos de viaje', _('No tengo planes específicos de viaje'))
)
ESTADO_CIVIL_CHOICES = (
    ('CASADO', _('CASADO')),
    ('DIVORCIADO', _('DIVORCIADO')),
    ('SEPARADO', _('SEPARADO')),
    ('SOLTERO', _('SOLTERO')),
    ('VIUDO', _('VIUDO'))
)
VISA_CHOICES = (
    ('si', _('SI')),
    ('no', _('NO'))
)
LOGRADO_CHOICES = (
    ('', _('Seleccione')),('Graduado', _('GRADUADO')),
    ('Estudiando', _('ESTUDIANDO')),
    ('Otro', _('OTRO'))
)
TRABAJANDO_CHOICES = (
    ('', _('Seleccione')),('si', _('SI')),
    ('no', _('NO'))
)
GENERO_CHOICES = (
    ('', _('Seleccione')),
    ('Hombre', _('Hombre')),
    ('Mujer', _('Mujer'))
)
PAGAR_ESTUDIOS_CHOICES = (
    ('', _('Seleccione')),
    ('Ahorros-Personales', _('Ahorros personales')),
    ('Apoyo familiar', _('Apoyo familiar')),
    ('Credito', _('Crédito de un banco'))
)
NIVELES_ACADEMICOS = (
    (_('SECUNDARIA'), _('Bachillerato / Preparatoria')),
    (_('UNIVERSITARIO'), _('Pregrado / Licenciatura')),
    (_('POSTGRADO'), _('Postgrado / Maestría'))
)
NIVELES_INGLES = (
    (_('C1-C2'), _('Avanzado')),
    (_('B1'), _('Intermedio')),
    (_('B2'), _('Intermedio / Avanzado')),
    (_('A1'), _('Principiante')),
    (_('A2'), _('Principiante / Intermedio')),
)
STATUS_OPPORTUNITY_CHOICE = (
    ('P', _('Oportunidad')),
    ('O', _('Prospecto')),
    ('T', _('Tramite')),
    ('C', _('Concretado')),
    ('R', _('Cerrada')),
)
PAYMENT_STATUS_RECORDS_CHOICE = (
    ('P', 'PENDIENTE'),
    ('L', 'VENTA COMPLETADA'),
    ('C', 'VENTA CANCELADA'),
)
PROGRAM_TYPE_CHOICE = (
    ('', 'Seleccione'),
    ('Bachelor Degree (4y)', 'Bachelor Degree (4y)'),
    ('Degree (3y)', 'Degree (3y)'),
    ('Diploma (2y)', 'Diploma (2y)'),
    ('High School', 'High School'),
    ('Language Program', 'Language Program'),
    ('Maestría', 'Maestría'),
    ('Post Graduate Certificate (1y)', 'Post Graduate Certificate (1y)'),
    ('Postgraduate Certificate (2Y)', 'Postgraduate Certificate (2Y)'),
    ('Summer Camp', 'Summer Camp'),
    ('No Asignado', 'No Asignado'),
)
PAYMENT_METHOD_CHOICE = (
    ('', 'Seleccione'),
    ('Directo', 'Directo'),
    ('Applyboard', 'Applyboard'),
    ('Canadian Edge', 'Canadian Edge'),
)
TRAVEL_DOCUMENT_STATUS_CHOICE = (
    ('A', 'Aprobado'),
    ('P', 'Pendiente'),
    ('E', 'Eliminado')
)
TYPE_TRAVEL_DOCUMENT_CHOICE = (
    ('E', 'Enviado'),
    ('R', 'Recibido'),
)
# === Nuevo modelo migrado (HorarioContacto -> ContactSchedule) ===
class ContactSchedule(BaseModel):
    nombre = models.CharField(max_length=100)
    valor_anterior = models.CharField(max_length=100)  # removido db_column
    def __str__(self):
        return self.nombre
    class Meta:
        db_table = 'horario_contacto'
        managed = False
        verbose_name = _('Horario de Contacto')
        verbose_name_plural = _('Horarios de Contacto')
# ===== Migrated Models (Citas -> Appointment, Informacion -> Information) =====
class Information(BaseModel):

    # Eliminados choices duplicados locales (se usan globales)
    nombre = models.CharField(max_length=100, null=True, blank=True, verbose_name=_('Nombre'))
    apellido = models.CharField(max_length=100, null=True, blank=True, verbose_name=_('Apellido'))
    telefono = models.CharField(max_length=50, null=True, blank=True, verbose_name=_('Numero de Teléfono'))
    email = models.EmailField(db_index=True, max_length=80, null=True, blank=True,verbose_name=_('Correo Electronico'))
    direccion = models.TextField(null=True, blank=True, verbose_name=_('Dirección'))
    pais = models.ForeignKey('geography.Country', null=True, blank=True, on_delete=models.PROTECT)
    pais_nacimiento = models.ForeignKey('geography.Country', null=True, blank=True, on_delete=models.PROTECT, related_name='pais_nacimiento', verbose_name=_('Nacionalidad'))
    ciudad = models.ForeignKey('geography.City',null=True, blank=True, on_delete=models.PROTECT)
    pais_destino = models.ForeignKey('geography.Country', null=True, blank=False, related_name='pais_destino', default=0, on_delete=models.PROTECT, verbose_name=_('¿Destino de interés?'))
    ciudad_destino = models.ForeignKey('geography.City', related_name='ciudad_destino', null=True, blank=True, default=0, on_delete=models.PROTECT)
    usuario = models.ForeignKey('core.User', on_delete=models.CASCADE, blank=False, null=True)
    descripcion = models.TextField(null=True, blank=True, default='', verbose_name=_('Descripción'))
    fecha_inicio_programa = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Inicio'))
    fecha_fin_programa = models.DateField(null=True, blank=True, verbose_name=_('Fecha Final'))
    fecha_nacimiento = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Nacimiento'))
    categoria = models.ManyToManyField(Category)
    subcategoria = models.ForeignKey('catalog.Category', null=True, blank=True, on_delete=models.CASCADE, related_name="subcategoria")
    enterarse_citas = models.ForeignKey(Enterarse, null=True, blank=True, on_delete=models.PROTECT)
    respondido = models.BooleanField(blank=True, default=False, verbose_name=_('Respondido'))
    promo_code = models.CharField(max_length=15, null=True, blank=True,default="", verbose_name=_('Promo Code'))
    landing = models.CharField(max_length=50, null=True, blank=True, default="", verbose_name=_('Landing'))
    nivel_academico = models.CharField(max_length=80, null=True, blank=True, default="", choices=NIVELES_ACADEMICOS, verbose_name=_('Nivel académico'))
    alcanzado = models.CharField(max_length=20, default="", null=True, blank=True, choices=LOGRADO_CHOICES, verbose_name=_('Estatus del Nivel académico'))
    estudia_actualmente = models.BooleanField(default=False, null=True, blank=True, verbose_name=_('Estudia actualmente'))
    titulo_obtenido = models.CharField(max_length=80, null=True, blank=True, verbose_name=_('Título obtenido'))
    nivel_ingles = models.CharField(max_length=5, default="", null=True, blank=True, choices=NIVELES_INGLES, verbose_name=_('Nivel de ingles'))
    donde = models.CharField(max_length=80, null=True, blank=True, verbose_name=_('¿Donde?'))
    estado_civil = models.CharField(max_length=80,null=True, blank=True, default="", choices=ESTADO_CIVIL_CHOICES, verbose_name=_('Estado Civil'))
    visa = models.CharField(max_length=2, null=True, blank=True, default="", choices=VISA_CHOICES, verbose_name=_('Visa'))
    trabajas = models.CharField(max_length=2, null=True, blank=True, default="", choices=TRABAJANDO_CHOICES, verbose_name=_('¿Actualemnte te encuentras tabajando?'))
    genero = models.CharField(max_length=20, null=True, blank=True, default="", choices=GENERO_CHOICES, verbose_name=_('Sexo'))
    pagar_estudios = models.CharField(max_length=80, null=True, blank=True, default="", choices=PAGAR_ESTUDIOS_CHOICES, verbose_name=_('¿Como piensas pagar tus estudios?'))
    horario_contacto = models.CharField(max_length=200, null=True, blank=True, default="", choices=CONTACT_METHOD_CHOICES, verbose_name=_('¿Cuál medio prefieres para que te contacten?'))
    origen_lead = models.CharField(max_length=50, null=False, blank=False, default="Website", verbose_name=_('Origen del Lead'))
    estatus = models.CharField(max_length=1, choices=APPOINTMENT_STATUS_CHOICES, default='P', verbose_name=_('Estatus'))
    credencial = models.CharField(max_length=100, choices=CREDENTIAL_CHOICES, null=True, blank=True, default='', verbose_name=_('Credencial'))
    mes_inicio = models.CharField(max_length=25, default='', null=True, blank=True, verbose_name=_('Mes'))
    ano_inicio = models.IntegerField(null=True, blank=True, default=0, verbose_name=_('Año'))
    tiempo_estudio = models.IntegerField(default=0, null=True, blank=True, verbose_name=_('Tiempo de Estudio (Semanas)'))
    viajara = models.CharField(max_length=200, null=True, blank=True, default="", choices=TRAVEL_PLAN_CHOICES, verbose_name=_('¿Cuándo tienes planeado viajar?'))
    institucion = models.IntegerField(default=0, null=True, blank=True, verbose_name=_('Áreas Académicas'))
    id_niveles_academicos = models.ForeignKey('careers.AcademicLevel', null=True, blank=True, on_delete=models.SET_NULL)
    id_pagar_estudios = models.ForeignKey('finance.PayStudies', null=True, blank=True, on_delete=models.SET_NULL)
    id_horario_contacto = models.ForeignKey('crm.ContactSchedule', null=True, blank=True, on_delete=models.SET_NULL)
    def __str__(self):
        return str(self.pais_destino) if self.pais_destino else 'Information'
    def save(self, *args, **kwargs):
        if self.promo_code:
            promo_code = PromoCode.objects.filter(codigo=self.promo_code)
            if promo_code.exists():
                self.landing = promo_code.first().get_tipo_display()
        super().save(*args, **kwargs)
    class Meta:
        db_table = 'informacion'
        managed = False
        verbose_name = _('Information')
        verbose_name_plural = _('Information Records')

class InformationCourseInstitution(BaseModel):
    informacion = models.ForeignKey('crm.Information', on_delete=models.PROTECT)
    sede = models.IntegerField(null=False, blank=False, verbose_name=_('Sede'))
    curso_sede = models.IntegerField(null=True, blank=True, default=0, verbose_name=_('Cursos'))

    class Meta:
        db_table = 'informacion_cursos_institucion'
        verbose_name = _('Información Cursos')
        verbose_name_plural = _('Informaciones Cursos')

class Appointment(BaseModel):
    # Eliminados choices duplicados locales (se usan globales)
    usuario = models.ForeignKey('core.User', on_delete=models.CASCADE, blank=False, null=True)
    pais_destino = models.ForeignKey('geography.Country', null=False, blank=False, related_name='pais_destino_cita', default=0, on_delete=models.PROTECT)
    ciudad_destino = models.ForeignKey('geography.City', related_name='ciudad_destino_cita', null=True, blank=True, default=0, on_delete=models.PROTECT)
    descripcion = models.TextField(null=False, blank=False, default="", verbose_name=_('Descripción'))
    fecha_inicio_programa = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Inicio'))
    fecha_fin_programa = models.DateField(null=True, blank=True, verbose_name=_('Fecha Final'))
    categoria = models.ManyToManyField(Category)
    subcategoria = models.ForeignKey('catalog.Category', null=True, blank=True, on_delete=models.PROTECT, related_name="subcategoria_cita")
    estatus = models.CharField(max_length=1, choices=APPOINTMENT_STATUS_CHOICES, default='P', verbose_name=_('Estatus'))
    credencial = models.CharField(max_length=100, choices=CREDENTIAL_CHOICES, null=True, blank=True, default='', verbose_name=_('Credencial'))
    evento = models.CharField(max_length=200, null=True, blank=True, default='', verbose_name=_('webinar'))
    mes_inicio = models.CharField(max_length=25, default='', null=True, blank=True, verbose_name=_('Mes'))
    ano_inicio = models.IntegerField(null=True, blank=True, default=0, verbose_name=_('Año'))
    tiempo_estudio = models.IntegerField(default=0, null=True, blank=True, verbose_name=_('Tiempo de Estudio (Semanas)'))
    enterarse_citas = models.ForeignKey(Enterarse, null=True, blank=True, on_delete=models.PROTECT)
    horario_contacto = models.CharField(max_length=200, null=True, blank=True, default="", choices=CONTACT_METHOD_CHOICES, verbose_name=_('¿Cuál medio prefieres para que te contacten?'))
    viajara = models.CharField(max_length=200, null=True, blank=True, default="", choices=TRAVEL_PLAN_CHOICES, verbose_name=_('¿Cuándo tienes planeado viajar?'))
    institucion = models.IntegerField(default=0, null=True, blank=True, verbose_name=_('Áreas Académicas'))
    id_horario_contacto = models.ForeignKey('crm.ContactSchedule', null=True, blank=True, on_delete=models.SET_NULL)
    origen_lead = models.CharField(max_length=50, null=False, blank=False, default="Website", verbose_name=_('Origen del Lead'))
    promo_code = models.CharField(max_length=15, null=True, blank=True, default="", verbose_name=_('Promo Code'))
    landing = models.CharField(max_length=50, null=True, blank=True, default="", verbose_name=_('Landing'))
    def __str__(self):
        return self.subcategoria.nombre if self.subcategoria else 'Appointment'
    def save(self, *args, **kwargs):
        if self.promo_code:
            promo_code = PromoCode.objects.filter(codigo=self.promo_code)
            if promo_code.exists():
                self.landing = promo_code.first().get_tipo_display()
        super().save(*args, **kwargs)
    class Meta:
        db_table = 'citas'
        managed = False
        verbose_name = _('Appointment')
        verbose_name_plural = _('Appointments')

# Proxies legacy (mantener nomenclatura pero ahora en inglés)
class InformationLegacy(Information):
    class Meta:
        proxy = True
        verbose_name = _('Información (legacy)')
        verbose_name_plural = _('Informaciones (legacy)')
class AppointmentLegacy(Appointment):
    class Meta:
        proxy = True
        verbose_name = _('Cita Agendada (legacy)')
        verbose_name_plural = _('Citas Agendadas (legacy)')

# ===== Reportes =====
class ReportFilter(BaseModel):
    nombre = models.CharField(max_length=50, blank=True, null=True)
    tipo = models.CharField(max_length=50, blank=True, null=True)
    multiple = models.BooleanField(default=False)
    autocompletar = models.BooleanField(default=False)
    class Meta:
        db_table = 'filtros'
        managed = False
        verbose_name = _('Filtro (CRM)')
        verbose_name_plural = _('Filtros (CRM)')

class ReportGroup(BaseModel):
    nombre = models.CharField(max_length=50, blank=True, null=True)
    tipo = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        db_table = 'tabla_definicion_agrupar'
        managed = False
        verbose_name = _('Agrupar reporte')
        verbose_name_plural = _('Agrupar reportes')

FORMAT_CHOICES = (
    ('reporte', _('Reporte')),
    ('grafico', _('Gráfico')),
    ('todos', _('Todos')),
)
class ReportType(BaseModel):
    nombre = models.CharField(max_length=50, blank=True, null=True)
    tabla = models.CharField(max_length=50, blank=True, null=True)
    codigo_reporte = models.CharField(max_length=100, blank=True, null=True)
    formato_reporte = models.CharField(max_length=50, choices=FORMAT_CHOICES, blank=True, null=True)
    grupos = models.ManyToManyField('crm.ReportGroup', through='crm.ReportTypeGroupAssociation')
    filtros = models.ManyToManyField('crm.ReportFilter', through='crm.ReportTypeFilterAssociation')

    class Meta:
        db_table = 'tablas_reportes'
        managed = False
        verbose_name = _('Tipo de Reporte')
        verbose_name_plural = _('Tipos de Reporte')

class ReportTypeGroupAssociation(BaseModel):
    grupo = models.ForeignKey('crm.ReportGroup', on_delete=models.PROTECT)
    tipo_reporte = models.ForeignKey('crm.ReportType', on_delete=models.PROTECT)

    class Meta:
        db_table = 'tabla_reportes_agrupar_xtabla'
        managed = False
        verbose_name = _('Asociación Grupo/Reporte')
        verbose_name_plural = _('Asociaciones Grupo/Reporte')

class ReportTypeFilterAssociation(BaseModel):
    filtro = models.ForeignKey('crm.ReportFilter', on_delete=models.PROTECT)
    tipo_reporte = models.ForeignKey('crm.ReportType', on_delete=models.PROTECT)

    class Meta:
        db_table = 'tabla_reportes_filtros'
        managed = False
        verbose_name = _('Asociación Filtro/Reporte')
        verbose_name_plural = _('Asociaciones Filtro/Reporte')

class ReportField(BaseModel):
    tipo_reporte = models.ForeignKey('crm.ReportType', on_delete=models.CASCADE)
    nombre = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        db_table = 'tablas_reportes_campos'
        managed = False
        verbose_name = _('Campo de Reporte')
        verbose_name_plural = _('Campos de Reporte')

class ReportFilterOption(BaseModel):
    filtro = models.ForeignKey('crm.ReportFilter', null=True, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=50, blank=True, null=True)
    tipo = models.CharField(max_length=50, blank=True, null=True)
    multiple = models.BooleanField(default=False)
    autocompletar = models.BooleanField(default=False)

    class Meta:
        db_table = 'filtros_opciones'
        managed = False
        verbose_name = _('Opción de Filtro')
        verbose_name_plural = _('Opciones de Filtro')

class CommissionType(BaseModel):
    nombre = models.CharField(max_length=150)

    class Meta:
        db_table = 'tipo_comision'
        managed = False
        verbose_name = _('Tipo Comisión')
        verbose_name_plural = _('Tipos de Comisión')

class Commission(BaseModel):
    instituciones = models.ManyToManyField('institutions.Institution')
    categoria = models.ForeignKey('catalog.Category', on_delete=models.CASCADE)
    tipos_comision = models.ManyToManyField('crm.CommissionType', through='crm.CommissionTypeCommission')
    terminos = models.TextField()

    class Meta:
        db_table = 'comisiones'
        managed = False
        verbose_name = _('Comisión')
        verbose_name_plural = _('Comisiones')

class CommissionTypeCommission(BaseModel):
    tipo_comision = models.ForeignKey('crm.CommissionType', on_delete=models.CASCADE)
    comision = models.ForeignKey('crm.Commission', on_delete=models.CASCADE)
    ganancia = models.DecimalField(max_digits=5, decimal_places=2)

    class Meta:
        db_table = 'comisiones_tipo_comision'
        managed = False
        verbose_name = _('Comisión vs Tipo')
        verbose_name_plural = _('Comisiones vs Tipos')

class AssignmentProbability(BaseModel):
    nombre = models.CharField(max_length=50, blank=True, null=True)
    class Meta:
        db_table = 'probabilidad'
        managed = False
        verbose_name = _('Probabilidad de Asignación')
        verbose_name_plural = _('Probabilidades de Asignación')

class Opportunity(BaseModel):
    asesor = models.ForeignKey('core.User', null=True, related_name='opportunity_advisor', on_delete=models.PROTECT)
    estudiante = models.ForeignKey('core.User', null=True, related_name='opportunity_student', on_delete=models.PROTECT)
    informacion = models.ForeignKey('crm.Information', null=True, related_name='opportunity_information', on_delete=models.PROTECT)
    citas = models.ManyToManyField('crm.Appointment')
    cotizaciones = models.ManyToManyField('quotations.Quotation')
    planillas_en_linea = models.ManyToManyField('payment_orders.OnlineRegistrationForm')
    probabilidad = models.ForeignKey('crm.AssignmentProbability', null=True, on_delete=models.SET_NULL)
    documentos_viaje = models.ManyToManyField('media.TravelDocument')
    oficina = models.ForeignKey('core.Offices', null=True, on_delete=models.SET_NULL)
    estatus = models.CharField(max_length=1, choices=STATUS_OPPORTUNITY_CHOICE, default='P')
    visto = models.BooleanField(default=False)

    class Meta:
        db_table = 'oportunidades'
        managed = False
        verbose_name = _('Oportunidad')
        verbose_name_plural = _('Oportunidades')

FOLLOW_TYPE_CHOICES = (
    ('E', 'Estatus'),
    ('S', 'Seguimiento'),
)
class FollowType(BaseModel):
    nombre = models.CharField(max_length=150)
    tipo = models.CharField(max_length=1, choices=FOLLOW_TYPE_CHOICES, default='S')
    code = models.CharField(max_length=3, unique=True)
    posicion = models.PositiveSmallIntegerField(default=0)

    class Meta:
        db_table = 'tipo_seguimiento'
        managed = False
        verbose_name = _('Tipo Seguimiento')
        verbose_name_plural = _('Tipos de Seguimiento')

class OpportunityStatusCycle(BaseModel):
    opportunity = models.ForeignKey('crm.Opportunity', on_delete=models.PROTECT, related_name='ciclos')
    student = models.ForeignKey('core.User', on_delete=models.PROTECT, related_name='ciclos_oportunidad')
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = 'oportunidad_estatus_historial_ciclo'
        managed = False
        verbose_name = _('Ciclo Estatus Oportunidad')
        verbose_name_plural = _('Ciclos Estatus Oportunidad')

class OpportunityStatusHistory(BaseModel):
    status_line = models.ForeignKey('crm.OpportunityStatusCycle', blank=True, null=True, on_delete=models.PROTECT,
                                    related_name='historial')
    opportunity = models.ForeignKey('crm.Opportunity', blank=True, null=True, related_name='historial_estatus',
                                    on_delete=models.PROTECT)
    student = models.ForeignKey('core.User', related_name='historial_estatus_estudiante', on_delete=models.PROTECT,
                                default=None)
    previous_status = models.ForeignKey('crm.FollowType', blank=True, null=True, default=None,
                                        related_name='estatus_anterior', on_delete=models.SET_NULL)
    new_status = models.ForeignKey('crm.FollowType', related_name='estatus_nuevo', on_delete=models.PROTECT)
    changed_by = models.ForeignKey('core.User', on_delete=models.PROTECT, related_name='cambiado_por')
    class Meta:
        db_table = 'oportunidad_estatus_historial'
        managed = False
        verbose_name = _('Historial Estatus Oportunidad')
        verbose_name_plural = _('Historiales Estatus Oportunidad')

class OpportunityVisaProcessStatus(BaseModel):
    oportunidad_estatus_historial = models.ForeignKey('crm.OpportunityStatusHistory', related_name='visa_process', on_delete=models.PROTECT)
    requires_visa_process = models.BooleanField(default=False, verbose_name=_('¿Requiere Proceso de Visa?'))
    immigration_support = models.FileField(upload_to=immigration_support_upload_to, verbose_name=_('Adjuntar documento'), null=True,  blank=True)
    class Meta:
        db_table = 'oportunidad_estatus_historial_proceso_visa'
        managed = False
        verbose_name = _('Proceso Visa')
        verbose_name_plural = _('Procesos Visa')

class OpportunityStatusLCRegistration(BaseModel):
    oportunidad_estatus_historial = models.ForeignKey('crm.OpportunityStatusHistory', related_name='registros_lc', on_delete=models.PROTECT)
    escuela = models.ForeignKey('institutions.Institution', null=True, blank=True, related_name='registros_lc_escuela', on_delete=models.PROTECT)
    tiene_registro_lc = models.BooleanField(default=False, verbose_name=_('¿Tienes registro LC?'))
    is_family_group = models.BooleanField(default=False, verbose_name=_('¿Es Grupo Familiar?'))
    planilla = models.ForeignKey('payment_orders.OnlineRegistrationForm', null=True, blank=True, related_name='registros_lc_planilla', on_delete=models.PROTECT)
    fecha_pago = models.DateField(verbose_name=_('Fecha de Pago'), null=True, blank=True)
    numero_orden = models.CharField(max_length=255, verbose_name=_('Número de Orden'), null=True, blank=True)
    nombre_pagador = models.CharField(max_length=255, verbose_name=_('Nombre del Pagador'), null=True, blank=True)
    monto_pagado = models.DecimalField(max_digits=10, decimal_places=2, verbose_name=_('Monto Pagado'), null=True, blank=True)
    status_pago = models.CharField(max_length=30, choices=PAYMENT_STATUS_RECORDS_CHOICE, default='P', verbose_name=_('Estatus para el pago'))
    moneda = models.CharField(max_length=4, verbose_name=_('Moneda'), default='USD')
    class Meta:
        db_table = 'oportunidad_estatus_historial_registro_lc'
        managed = False
        verbose_name = _('Registro LC')
        verbose_name_plural = _('Registros LC')

class OpportunityStatusInstitutionRegistration(BaseModel):
    oportunidad_estatus_historial = models.ForeignKey('crm.OpportunityStatusHistory', related_name='registros_escuela', on_delete=models.PROTECT)
    escuela = models.ForeignKey('institutions.Institution', related_name='registros_escuela_escuela', on_delete=models.PROTECT, null=True, blank=True)
    planilla = models.ForeignKey('payment_orders.OnlineRegistrationForm', related_name='registros_escuela_planilla', null=True, blank=True, on_delete=models.PROTECT)
    cotizacion = models.ForeignKey('quotations.Quotation', related_name='registros_escuela_cotizacion', null=True, blank=True, on_delete=models.PROTECT)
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
        managed = False
        verbose_name = _('Registro Escuela')
        verbose_name_plural = _('Registros Escuela')

class FormInput(BaseModel):
    nombre = models.CharField(max_length=50)
    tipo_dato = models.CharField(max_length=50)

    class Meta:
        db_table = 'planilla_inputs'
        managed = False
        verbose_name = _('Input')
        verbose_name_plural = _('Inputs')

class InstitutionForm(BaseModel):
    nombre = models.CharField(max_length=150)
    ruta_archivo = models.FilePathField(path='.')
    institucion = models.ForeignKey('institutions.Institution', on_delete=models.PROTECT)
    entradas = models.ManyToManyField('crm.FormInput', db_table='institutionform_inputs')

    def __str__(self):
        return self.nombre
    class Meta:
        db_table = 'planilla_institucion'
        managed = False
        verbose_name = _('Planilla Institución')
        verbose_name_plural = _('Planillas Institución')

class EnrollmentTemplate(BaseModel):
    institucion = models.ForeignKey('institutions.Institution', on_delete=models.PROTECT)
    ruta_archivo = models.CharField(max_length=200)

    class Meta:
        db_table = 'plantilla_inscripcion'
        managed = False
        verbose_name = _('Plantilla Inscripción')
        verbose_name_plural = _('Plantillas Inscripción')

class LandingStudent(BaseModel):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100, null=True, blank=True)
    email = models.EmailField(max_length=80)
    nacionalidad = models.ForeignKey('geography.Country', null=True, blank=True, on_delete=models.PROTECT, related_name='landing_nationality')
    ciudad = models.ForeignKey('geography.City', null=True, blank=True, on_delete=models.PROTECT)
    telefono_movil = models.CharField(max_length=20, null=True, blank=True)
    origen = models.CharField(max_length=50, default='Normal')

    class Meta:
        db_table = 'usuario_estudiante_landings'
        managed = False
        verbose_name = _('Estudiante Landing')
        verbose_name_plural = _('Estudiantes Landing')

class IncompleteStudent(BaseModel):
    usuario = models.OneToOneField('core.User', db_index=True, unique=True, on_delete=models.PROTECT, related_name='incomplete_student')
    asesor = models.ForeignKey('core.User', null=True, blank=True, related_name='incomplete_student_advisor', on_delete=models.PROTECT)
    oficina = models.ForeignKey('core.Offices', null=True, on_delete=models.SET_NULL)
    oportunidad = models.ForeignKey('crm.Opportunity', null=True, blank=True, related_name='incomplete_student_opportunity', on_delete=models.PROTECT)
    visto = models.BooleanField(default=False)
    activo = models.BooleanField(default=True)
    class Meta:
        db_table = 'usuario_estudiante_crm'
        managed = False
        verbose_name = _('Estudiante Incompleto')
        verbose_name_plural = _('Estudiantes Incompletos')

class FollowUp(BaseModel):
    oportunidad = models.ForeignKey('crm.Opportunity', related_name='followups', null=True, on_delete=models.PROTECT)
    estudiante_incompleto = models.ForeignKey('crm.IncompleteStudent', related_name='incomplete_student', null=True, on_delete=models.PROTECT)
    usuario = models.ForeignKey('core.User', null=True, blank=True, related_name='followup_user', on_delete=models.PROTECT)
    asesor = models.ForeignKey('core.User', on_delete=models.PROTECT, null=True)
    tipo = models.ForeignKey('crm.FollowType', on_delete=models.PROTECT, null=True)
    descripcion = models.CharField(max_length=500, default='')

    class Meta:
        db_table = 'seguimientos'
        managed = False
        verbose_name = _('Seguimiento')
        verbose_name_plural = _('Seguimientos')

class AdvisorAudit(BaseModel):
    asesor = models.ForeignKey('core.User', related_name='advisor_audit_advisor', on_delete=models.PROTECT)
    estudiante = models.ForeignKey('core.User', related_name='advisor_audit_student', on_delete=models.PROTECT)
    descripcion = models.TextField(null=True, blank=True)
    referencia_archivo = models.CharField(max_length=500, null=True, blank=True)
    externo = models.BooleanField(default=False)
    institucion = models.ForeignKey('institutions.Institution', null=True, blank=True, on_delete=models.PROTECT, related_name='advisor_audit_institution')
    monto = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0)
    cotizaciones = models.ManyToManyField('quotations.Quotation')
    cotizaciones_externas = models.ManyToManyField('crm.ExternalQuotation')
    seguimientos = models.ManyToManyField('crm.FollowUp')
    planillas_en_linea = models.ManyToManyField('payment_orders.OnlineRegistrationForm')
    nuevos_leads = models.ManyToManyField('crm.Information')

    class Meta:
        db_table = 'auditoria_asesores'
        managed = False
        verbose_name = _('Auditoría Asesor')
        verbose_name_plural = _('Auditorías Asesores')

class AdvisorUser(models.Model):
    usuario = models.OneToOneField('core.User', null=True, blank=True, on_delete=models.CASCADE, related_name='advisor_user')
    class Meta:
        db_table = 'asesores_crm'
        managed = False
        verbose_name = _('Asesor CRM')
        verbose_name_plural = _('Asesores CRM')

class ExternalQuotation(BaseModel):
    EXTERNAL_STATUS = (
        ('S', _('Asociada')),
        ('R', _('Rechazada')),
        ('P', _('Pendiente')),
        ('C', _('Cerrada'))
    )
    estudiante = models.ForeignKey('core.User', related_name='external_quote_student', on_delete=models.PROTECT)
    asesor = models.ForeignKey('core.User', related_name='external_quote_advisor', on_delete=models.PROTECT)
    oportunidad = models.ForeignKey('crm.Opportunity', null=True, on_delete=models.PROTECT, related_name='external_quotation_opportunity')
    referencia_archivo = models.FileField(max_length=200, null=True, blank=True, upload_to='cotizaciones_externas')
    correlativo = models.ForeignKey('finance.CorrelativeLetters', null=True, default=4, related_name='external_correlative', on_delete=models.CASCADE)
    institucion = models.ForeignKey('institutions.Institution', null=True, on_delete=models.PROTECT)
    monto = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0)
    programa = models.CharField(max_length=255, null=True, blank=True)
    precio_semana = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0)
    semanas = models.IntegerField(blank=True, null=True, default=0)
    estatus = models.CharField(max_length=1, choices=EXTERNAL_STATUS, default='P')

    class Meta:
        db_table = 'cotizaciones_externas'
        managed = False
        verbose_name = _('Cotización Externa')
        verbose_name_plural = _('Cotizaciones Externas')

class TravelDocument(BaseModel):
    oportunidad = models.ForeignKey('crm.Opportunity', on_delete=models.CASCADE)
    class Meta:
        db_table = 'documentos_viaje_crm'
        managed = False
        verbose_name = _('Documento de Viaje')
        verbose_name_plural = _('Documentos de Viaje')

class TravelDocumentDetail(BaseModel):

    documento_viaje = models.ForeignKey('crm.TravelDocument', related_name='details', on_delete=models.CASCADE)
    nombre = models.CharField(max_length=50)
    referencia_archivo = models.FileField(max_length=200, upload_to='documentos_viaje')
    estatus = models.CharField(max_length=1, choices=TRAVEL_DOCUMENT_STATUS_CHOICE, default='')
    tipo = models.CharField(max_length=1, choices=TYPE_TRAVEL_DOCUMENT_CHOICE, default='E')

    class Meta:
        db_table = 'documentos_viaje_detalle_crm'
        managed = False
        verbose_name = _('Detalle Documento de Viaje')
        verbose_name_plural = _('Detalles Documento de Viaje')

class MailTemplate(BaseModel):
    nombre = models.CharField(max_length=200, default='template name')
    asunto = models.CharField(max_length=255, default='template subject')
    contenido = models.TextField(blank=True)
    json = models.TextField(blank=True)

    class Meta:
        db_table = 'template_correo'
        managed = False
        verbose_name = _('Template Correo')
        verbose_name_plural = _('Templates Correo')

class Variable(BaseModel):
    nombre = models.CharField(max_length=255)
    nombre_codigo = models.CharField(max_length=100)

    class Meta:
        db_table = 'variables'
        managed = False
        verbose_name = _('Variable')
        verbose_name_plural = _('Variables')

class News(BaseModel):
    titulo = models.CharField(max_length=200)
    contenido = models.TextField()
    imagen = models.FileField(max_length=200, null=True, blank=True, upload_to='noticias_crm')
    estatus = models.BooleanField(default=True)
    hora = models.TimeField(auto_now_add=True, editable=False)

    def __str__(self):
        return self.titulo
    class Meta:
        db_table = 'noticias'
        managed = False
        verbose_name = _('Noticia')
        verbose_name_plural = _('Noticias')
        ordering = ('-created_at',)
        get_latest_by = 'created_at'

class ReassignmentHistory(BaseModel):
    asesor = models.ForeignKey('core.User', null=True, related_name='reassignment_advisor', on_delete=models.PROTECT)
    estudiante = models.ForeignKey('core.User', null=True, related_name='reassignment_student', on_delete=models.PROTECT)
    fecha_reasignacion = models.DateTimeField(auto_now_add=True)
    oficina = models.ForeignKey('core.Offices', null=True, on_delete=models.SET_NULL)

    class Meta:
        db_table = 'historial_reasignacion'
        managed = False
        verbose_name = _('Historial Reasignación')
        verbose_name_plural = _('Historial Reasignaciones')

class InstitutionFormOpportunity(BaseModel):
    planilla = models.ForeignKey('crm.InstitutionForm', on_delete=models.CASCADE)
    oportunidad = models.ForeignKey('crm.Opportunity', on_delete=models.PROTECT)
    valores = models.ManyToManyField('crm.FormInput', through='crm.InstitutionFormOpportunityValue', through_fields=('form_opportunity', 'input'))
    archivo_pdf = models.FileField(max_length=200, default='')
    class Meta:
        db_table = 'planilla_institucion_oportunidad'
        managed = False
        verbose_name = _('Planilla Institución Oportunidad')
        verbose_name_plural = _('Planillas Institución Oportunidad')

class InstitutionFormOpportunityValue(BaseModel):
    formulario_oportunidad = models.ForeignKey('crm.InstitutionFormOpportunity', related_name='values', on_delete=models.CASCADE)
    entrada = models.ForeignKey('crm.FormInput', related_name='values', on_delete=models.CASCADE)
    valor = models.CharField(max_length=250, blank=True, null=True)

    class Meta:
        db_table = 'planilla_institucion_oportunidad_value'
        managed = False
        verbose_name = _('Valor Planilla Oportunidad')
        verbose_name_plural = _('Valores Planilla Oportunidad')
ESTATUS_CHOICES = (
    ('P', _('Pendiente')), ('A', _('Aprobado')),
    ('R', _('Reprobado')), ('I', _('Inactivo'))
)

class AppointmentForAcademicConsultation(BaseModel):
    nombre = models.CharField(
        max_length=100, null=False, blank=False, verbose_name=_('Nombre'))
    apellido = models.CharField(
        max_length=100, null=False, blank=False, verbose_name=_('Apellido'))
    email = models.EmailField(
        max_length=80,
        null=False,
        blank=False,
        default='',
        verbose_name=_('Correo Electronico'))
    telefono = models.CharField(
        max_length=20,
        null=True,
        blank=True,
        verbose_name=_('Numero de Teléfono'))
    estatus = models.CharField(
        choices=ESTATUS_CHOICES,
        default='P',
        max_length=1,
        null=True,
        blank=True,
        verbose_name=_('Estatus'))
    motivo = models.TextField(
        null=False, blank=False, verbose_name=_('Descripción'))
    pais = models.ForeignKey(
        'geography.Country', null=False, blank=False, on_delete=models.PROTECT)
    respondido = models.BooleanField(
        blank=True, default=False, verbose_name=_('Respondido'))

    def __str__(self):
        return self.email
    class Meta:
        db_table = 'citas_consulta_academica'
        verbose_name = _('Cita para Consulta Académica')
        verbose_name_plural = _('Citas para Consultas Académicas')

class AppointmentsCourseInstitution(BaseModel):
    cita = models.ForeignKey('crm.Appointment', on_delete=models.CASCADE)
    sede = models.IntegerField(null=False, blank=False, verbose_name=_('Sede'))
    curso_sede = models.IntegerField(null=True, blank=True, default=0, verbose_name=_('Cursos Sedes'))
    programa_sede = models.IntegerField(null=True, blank=True, default=0, verbose_name=_('Programas Sedes'))

    class Meta:
        db_table = 'citas_cursos_institucion'
        verbose_name = _('Cita Curso o Institucion')
        verbose_name_plural = _('Citas Cursos o Instituciones')

class AppointmentsReservations(BaseModel):
    fecha = models.DateTimeField(default=timezone.now)
    cotizacion_curso = models.ManyToManyField('quotations.QuotationCampusCourse')
    cita= models.ForeignKey('crm.Appointment', null=False, blank=False, on_delete=models.CASCADE)

    class Meta:
        db_table = 'citas_reservas'
        verbose_name = _('Cita Reservada')
        verbose_name_plural = _('Citas Reservadas')
# ===== Proxies legacy (compatibilidad) =====
# Nota: se mantienen mismos nombres en español para código existente. Se emite advertencia de deprecación.

def _warn(name, replacement):
    warnings.warn(f"{name} está deprecado. Usa {replacement} en crm.models", DeprecationWarning, stacklevel=2)
class CitasReservas(AppointmentsReservations):
    class Meta:
        proxy = True
        verbose_name = _('Cita Reservada (legacy)')
        verbose_name_plural = _('Citas Reservadas (legacy)')

class Probabilidad(AssignmentProbability):
    class Meta:
        proxy = True
        verbose_name = _('Probabilidad (legacy)')
        verbose_name_plural = _('Probabilidades (legacy)')

class Filtros(ReportFilter):
    class Meta:
        proxy = True
        verbose_name = _('Filtro (legacy)')
        verbose_name_plural = _('Filtros (legacy)')

class AgruparXTabla(ReportGroup):
    class Meta:
        proxy = True
        verbose_name = _('Agrupar (legacy)')
        verbose_name_plural = _('Agrupar (legacy)')

class TablaReportes(ReportType):
    class Meta:
        proxy = True
        verbose_name = _('Tabla Reporte (legacy)')
        verbose_name_plural = _('Tablas Reporte (legacy)')

class TablaReportesAgruparXTabla(ReportTypeGroupAssociation):
    class Meta:
        proxy = True
        verbose_name = _('Asociación Grupo/Reporte (legacy)')
        verbose_name_plural = _('Asociaciones Grupo/Reporte (legacy)')

class FiltrosAsociados(ReportTypeFilterAssociation):
    class Meta:
        proxy = True
        verbose_name = _('Asociación Filtro/Reporte (legacy)')
        verbose_name_plural = _('Asociaciones Filtro/Reporte (legacy)')

class CamposTabla(ReportField):
    class Meta:
        proxy = True
        verbose_name = _('Campo (legacy)')
        verbose_name_plural = _('Campos (legacy)')

class OpcionFiltros(ReportFilterOption):
    class Meta:
        proxy = True
        verbose_name = _('Opción Filtro (legacy)')
        verbose_name_plural = _('Opciones Filtro (legacy)')

class TipoComision(CommissionType):
    class Meta:
        proxy = True
        verbose_name = _('Tipo Comisión (legacy)')
        verbose_name_plural = _('Tipos Comisión (legacy)')

class Comisiones(Commission):
    class Meta:
        proxy = True
        verbose_name = _('Comisión (legacy)')
        verbose_name_plural = _('Comisiones (legacy)')

class ComisionesTipoComision(CommissionTypeCommission):
    class Meta:
        proxy = True
        verbose_name = _('Comisión vs Tipo (legacy)')
        verbose_name_plural = _('Comisiones vs Tipos (legacy)')

class Oportunidades(Opportunity):
    class Meta:
        proxy = True
        verbose_name = _('Oportunidad (legacy)')
        verbose_name_plural = _('Oportunidades (legacy)')

class TipoSeguimientos(FollowType):
    class Meta:
        proxy = True
        verbose_name = _('Tipo Seguimiento (legacy)')
        verbose_name_plural = _('Tipos Seguimiento (legacy)')

class OpportunityStatusHistoryCycle(OpportunityStatusCycle):
    class Meta:
        proxy = True
        verbose_name = _('Ciclo Estatus (legacy)')
        verbose_name_plural = _('Ciclos Estatus (legacy)')

# Se mantiene OpportunityStatusHistory sin proxy adicional (nombre coincide).
# Se mantiene OpportunityVisaProcessStatus sin proxy adicional (nombre coincide).
class OpportunityStatusHistoryRegistrationLC(OpportunityStatusLCRegistration):
    class Meta:
        proxy = True
        verbose_name = _('Registro LC (legacy)')
        verbose_name_plural = _('Registros LC (legacy)')

class OpportunityStatusHistoryRegistrationInstitution(OpportunityStatusInstitutionRegistration):
    class Meta:
        proxy = True
        verbose_name = _('Registro Escuela (legacy)')
        verbose_name_plural = _('Registros Escuela (legacy)')

class Values(InstitutionFormOpportunityValue):
    class Meta:
        proxy = True
        verbose_name = _('Value (legacy)')
        verbose_name_plural = _('Values (legacy)')
# Exportación controlada
__all__ = [
    # Añadido ContactSchedule a export
    'ContactSchedule','ReportFilter','ReportGroup','ReportType','ReportTypeGroupAssociation','ReportTypeFilterAssociation','ReportField','ReportFilterOption',
    'CommissionType','Commission','CommissionTypeCommission',
    'AssignmentProbability','Opportunity','FollowType','OpportunityStatusCycle','OpportunityStatusHistory','OpportunityVisaProcessStatus',
    'OpportunityStatusLCRegistration','OpportunityStatusInstitutionRegistration',
    'FormInput','InstitutionForm','EnrollmentTemplate','InstitutionFormOpportunity','InstitutionFormOpportunityValue',
    'LandingStudent','IncompleteStudent','FollowUp',
    'AdvisorAudit','AdvisorUser','ExternalQuotation','TravelDocument','TravelDocumentDetail',
    'MailTemplate','Variable','News','ReassignmentHistory',
    'Probabilidad','Filtros','AgruparXTabla','TablaReportes','TablaReportesAgruparXTabla','FiltrosAsociados','CamposTabla','OpcionFiltros',
    'TipoComision','Comisiones','ComisionesTipoComision','Oportunidades','TipoSeguimientos','OpportunityStatusHistoryCycle',
    'OpportunityStatusHistoryRegistrationLC','OpportunityStatusHistoryRegistrationInstitution','ReassignmentHistory',
    'InstitutionFormOpportunity','Values'
]
