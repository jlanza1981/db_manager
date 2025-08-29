from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _
from django.apps import apps

from core.models import BaseModel
from share.choices.appointments import APPOINTMENT_STATUS_CHOICES, CREDENTIAL_CHOICES, \
    TRAVEL_PLAN_CHOICES, STATUS_APPOINTMENT_ACADEMIC_CHOICES, ACHIEVED_CHOICES, WORKING_CHOICES
from share.choices.choices import ACADEMIC_LEVELS_CHOICES, ENGLISH_LEVELS_CHOICES, MARITAL_STATUS_CHOICES, \
    GENDER_CHOICES, PAY_STUDY_CHOICES, CONTACT_METHOD_CHOICES
from share.choices.core import VISA_CHOICES


class Appointment(BaseModel):
    usuario = models.ForeignKey('core.User', on_delete=models.CASCADE, blank=False, null=True)
    pais_destino = models.ForeignKey('geography.Countries', null=False, blank=False, related_name='pais_destino_cita', default=0, on_delete=models.PROTECT)
    ciudad_destino = models.ForeignKey('geography.Cities', related_name='ciudad_destino_cita', null=True, blank=True, default=0, on_delete=models.PROTECT)
    descripcion = models.TextField(null=False, blank=False, default="", verbose_name=_('Descripción'))
    fecha_inicio_programa = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Inicio'))
    fecha_fin_programa = models.DateField(null=True, blank=True, verbose_name=_('Fecha Final'))
    categoria = models.ManyToManyField('catalog.Categories')
    subcategoria = models.ForeignKey('catalog.Categories', null=True, blank=True, on_delete=models.PROTECT, related_name="subcategoria_cita")
    estatus = models.CharField(max_length=1, choices=APPOINTMENT_STATUS_CHOICES, default='P', verbose_name=_('Estatus'))
    credencial = models.CharField(max_length=100, choices=CREDENTIAL_CHOICES, null=True, blank=True, default='', verbose_name=_('Credencial'))
    evento = models.CharField(max_length=200, null=True, blank=True, default='', verbose_name=_('webinar'))
    mes_inicio = models.CharField(max_length=25, default='', null=True, blank=True, verbose_name=_('Mes'))
    ano_inicio = models.IntegerField(null=True, blank=True, default=0, verbose_name=_('Año'))
    tiempo_estudio = models.IntegerField(default=0, null=True, blank=True, verbose_name=_('Tiempo de Estudio (Semanas)'))
    enterarse_citas = models.ForeignKey('marketing.FindOut', null=True, blank=True, on_delete=models.PROTECT)
    horario_contacto = models.CharField(max_length=200, null=True, blank=True, default="", choices=CONTACT_METHOD_CHOICES, verbose_name=_('¿Cuál medio prefieres para que te contacten?'))
    viajara = models.CharField(max_length=200, null=True, blank=True, default="", choices=TRAVEL_PLAN_CHOICES, verbose_name=_('¿Cuándo tienes planeado viajar?'))
    institucion = models.IntegerField(default=0, null=True, blank=True, verbose_name=_('Áreas Académicas'))
    id_horario_contacto = models.ForeignKey('catalog.ContactSchedule', null=True, blank=True, on_delete=models.SET_NULL)
    origen_lead = models.CharField(max_length=50, null=False, blank=False, default="Website", verbose_name=_('Origen del Lead'))
    promo_code = models.CharField(max_length=15, null=True, blank=True, default="", verbose_name=_('Promo Code'))
    landing = models.CharField(max_length=50, null=True, blank=True, default="", verbose_name=_('Landing'))

    def __str__(self):
        # Devuelve la primera categoría si existe, si no, string vacío
        return self.categoria.first().nombre if self.categoria.exists() else ''

    def save(self, *args, **kwargs):
        if self.promo_code:
            model = apps.get_model('marketing', 'PromoCode')
            promo_code = model.objects.filter(codigo=self.promo_code).first()
            if promo_code:
                self.landing = promo_code.get_tipo_display()
        super().save(*args, **kwargs)

    class Meta:
        db_table = 'citas'
        verbose_name = _('Cita Agendada')
        verbose_name_plural = _('Citas Agendadas')

class AppointmentForAcademicConsultation(BaseModel):
    nombre = models.CharField( max_length=100, null=False, blank=False, verbose_name=_('Nombre'))
    apellido = models.CharField(max_length=100, null=False, blank=False, verbose_name=_('Apellido'))
    email = models.EmailField(max_length=80, null=False, blank=False, default='', verbose_name=_('Correo Electronico'))
    telefono = models.CharField(max_length=20, null=True, blank=True, verbose_name=_('Numero de Teléfono'))
    estatus = models.CharField(choices=STATUS_APPOINTMENT_ACADEMIC_CHOICES, default='P', max_length=1, null=True, blank=True, verbose_name=_('Estatus'))
    motivo = models.TextField(null=False, blank=False, verbose_name=_('Descripción'))
    pais = models.ForeignKey('geography.Countries', null=False, blank=False, on_delete=models.PROTECT)
    respondido = models.BooleanField(blank=True, default=False, verbose_name=_('Respondido'))

    def __str__(self):
        return self.email
    class Meta:
        db_table = 'citas_consulta_academica'
        verbose_name = _('Cita para Consulta Académica')
        verbose_name_plural = _('Citas para Consultas Académicas')

class AppointmentsCourseInstitution(BaseModel):
    cita = models.ForeignKey('appointments.Appointment', on_delete=models.CASCADE)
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
    cita= models.ForeignKey('appointments.Appointment', null=False, blank=False, on_delete=models.CASCADE)

    class Meta:
        db_table = 'citas_reservas'
        verbose_name = _('Cita Reservada')
        verbose_name_plural = _('Citas Reservadas')

class Information(BaseModel):
    nombre = models.CharField(max_length=100, null=True, blank=True, verbose_name=_('Nombre'))
    apellido = models.CharField(max_length=100, null=True, blank=True, verbose_name=_('Apellido'))
    telefono = models.CharField(max_length=50, null=True, blank=True, verbose_name=_('Numero de Teléfono'))
    email = models.EmailField(db_index=True, max_length=80, null=True, blank=True,verbose_name=_('Correo Electronico'))
    direccion = models.TextField(null=True, blank=True, verbose_name=_('Dirección'))
    pais = models.ForeignKey('geography.Countries', null=True, blank=True, on_delete=models.PROTECT)
    pais_nacimiento = models.ForeignKey('geography.Countries', null=True, blank=True, on_delete=models.PROTECT, related_name='pais_nacimiento', verbose_name=_('Nacionalidad'))
    ciudad = models.ForeignKey('geography.Cities',null=True, blank=True, on_delete=models.PROTECT)
    pais_destino = models.ForeignKey('geography.Countries', null=True, blank=False, related_name='pais_destino', default=0, on_delete=models.PROTECT, verbose_name=_('¿Destino de interés?'))
    ciudad_destino = models.ForeignKey('geography.Cities', related_name='ciudad_destino', null=True, blank=True, default=0, on_delete=models.PROTECT)
    usuario = models.ForeignKey('core.User', on_delete=models.CASCADE, blank=False, null=True)
    descripcion = models.TextField(null=True, blank=True, default='', verbose_name=_('Descripción'))
    fecha_inicio_programa = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Inicio'))
    fecha_fin_programa = models.DateField(null=True, blank=True, verbose_name=_('Fecha Final'))
    fecha_nacimiento = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Nacimiento'))
    categoria = models.ManyToManyField('catalog.Categories')
    subcategoria = models.ForeignKey('catalog.Categories', null=True, blank=True, on_delete=models.CASCADE, related_name="subcategoria")
    enterarse_citas = models.ForeignKey('marketing.FindOut', null=True, blank=True, on_delete=models.PROTECT)
    respondido = models.BooleanField(blank=True, default=False, verbose_name=_('Respondido'))
    promo_code = models.CharField(max_length=15, null=True, blank=True,default="", verbose_name=_('Promo Code'))
    landing = models.CharField(max_length=50, null=True, blank=True, default="", verbose_name=_('Landing'))
    nivel_academico = models.CharField(max_length=80, null=True, blank=True, default="", choices=ACADEMIC_LEVELS_CHOICES, verbose_name=_('Nivel académico'))
    alcanzado = models.CharField(max_length=20, default="", null=True, blank=True, choices=ACHIEVED_CHOICES, verbose_name=_('Estatus del Nivel académico'))
    estudia_actualmente = models.BooleanField(default=False, null=True, blank=True, verbose_name=_('Estudia actualmente'))
    titulo_obtenido = models.CharField(max_length=80, null=True, blank=True, verbose_name=_('Título obtenido'))
    nivel_ingles = models.CharField(max_length=5, default="", null=True, blank=True, choices=ENGLISH_LEVELS_CHOICES, verbose_name=_('Nivel de ingles'))
    donde = models.CharField(max_length=80, null=True, blank=True, verbose_name=_('¿Donde?'))
    estado_civil = models.CharField(max_length=80,null=True, blank=True, default="", choices=MARITAL_STATUS_CHOICES, verbose_name=_('Estado Civil'))
    visa = models.CharField(max_length=2, null=True, blank=True, default="", choices=VISA_CHOICES, verbose_name=_('Visa'))
    trabajas = models.CharField(max_length=2, null=True, blank=True, default="", choices=WORKING_CHOICES, verbose_name=_('¿Actualemnte te encuentras tabajando?'))
    genero = models.CharField(max_length=20, null=True, blank=True, default="", choices=GENDER_CHOICES, verbose_name=_('Sexo'))
    pagar_estudios = models.CharField(max_length=80, null=True, blank=True, default="", choices=PAY_STUDY_CHOICES, verbose_name=_('¿Como piensas pagar tus estudios?'))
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
    id_horario_contacto = models.ForeignKey('catalog.ContactSchedule', null=True, blank=True, on_delete=models.SET_NULL)

    def __str__(self):
        return str(self.pais_destino) if self.pais_destino else ''

    def save(self, *args, **kwargs):
        if self.promo_code:
            model = apps.get_model('marketing', 'PromoCode')
            promo_code = model.objects.filter(codigo=self.promo_code).first()
            if promo_code:
                self.landing = promo_code.get_tipo_display()
        super().save(*args, **kwargs)

    class Meta:
        db_table = 'informacion'
        verbose_name = _('Solicitud de Información')
        verbose_name_plural = _('Solicitudes de Información')

class InformationCourseInstitution(BaseModel):
    informacion = models.ForeignKey('appointments.Information', on_delete=models.PROTECT)
    sede = models.IntegerField(null=False, blank=False, verbose_name=_('Sede'))
    curso_sede = models.IntegerField(null=True, blank=True, default=0, verbose_name=_('Cursos'))

    class Meta:
        db_table = 'informacion_cursos_institucion'
        verbose_name = _('Solicitud de Información Cursos')
        verbose_name_plural = _('Solicitudes de Información Cursos')

class CourseHeadquartersInfo(BaseModel):
    nombre = models.CharField(max_length=100, verbose_name=_('Nombre'))
    apellido = models.CharField(max_length=100, verbose_name=_('Apellido'))
    promo_code = models.CharField(max_length=50, null=True, blank=True, default='', verbose_name=_('Promo Code'))
    telefono = models.CharField(max_length=20, verbose_name=_('Numero de Teléfono'))
    email = models.EmailField(max_length=80, db_index=True, verbose_name=_('Correo Electronico'))
    pais = models.ForeignKey('geography.Countries', on_delete=models.PROTECT, verbose_name=_('País'), related_name='course_headquarters_info_country')
    ciudad = models.ForeignKey('geography.Cities', on_delete=models.PROTECT, verbose_name=_('Ciudad'), related_name='course_headquarters_info_city')
    nivel = models.CharField(max_length=20, verbose_name=_('Nivel de Ingles'))
    duracion = models.CharField(max_length=20, null=True, blank=True, verbose_name=_('Duración Aproximada'))
    descripcion = models.TextField(null=True, blank=True, verbose_name=_('Descripción'))
    fecha_inicio_programa = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Inicio'))
    enterarse = models.ForeignKey('marketing.FindOut', null=True, blank=True, on_delete=models.PROTECT)
    respondido = models.BooleanField(default=False, verbose_name=_('Respondido'))

    def __str__(self):
        return f"{self.nombre} {self.apellido}".strip()

    class Meta:
        db_table = 'informacion_curso_sede'
        verbose_name = _('Información de Cursos y Sedes')
        verbose_name_plural = _('Informaciones de Cursos y Sedes')