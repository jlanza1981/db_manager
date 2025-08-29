from django.core.validators import URLValidator
from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify
from core.models import BaseModel, SoftDeletionModel
from share.choices.institution import DATA_LOAD_CHOICES, STATUS_INSTITUTION_CHOICES, DATA_LOAD_CAMPUS_CHOICES, \
    STATUS_CAMPUS_CHOICES


class Institution(BaseModel):
    nombre = models.CharField(max_length=200, verbose_name=_('Nombre de la Institución'))
    url = models.SlugField(max_length=250, default='', blank=True)
    logo = models.ForeignKey('media.Multimedia', on_delete=models.PROTECT, verbose_name=_('Logo'), related_name='institution_logo')
    video = models.ForeignKey('media.Multimedia', null=True, on_delete=models.PROTECT, verbose_name=_('Video'), related_name='institution_video')
    url_video = models.TextField(null=True, blank=True, verbose_name=_('url youtube'))
    catalogo = models.ForeignKey('media.Multimedia', null=True, on_delete=models.PROTECT, verbose_name=_('Catalogo'), related_name='institution_catalog')
    descripcion = models.TextField(verbose_name=_('Descripción'))
    terminos = models.TextField(verbose_name=_('Terminos'))
    privado = models.BooleanField(default=True, verbose_name=_('Privado'))
    estado_carga = models.CharField(max_length=1, default='G', choices=DATA_LOAD_CHOICES, verbose_name=_('Estado Carga'))
    estatus = models.CharField(max_length=1, default='A', choices=STATUS_INSTITUTION_CHOICES,  verbose_name=_('Estatus'))
    publicado = models.BooleanField(default=False, verbose_name=_('Publicado'))

    def save(self, *args, **kwargs):
        self.url = slugify(self.nombre[:250])
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'institucion'
        verbose_name = _('Institución')
        verbose_name_plural = _('Instituciones')

class Campus(BaseModel):
    nombre = models.CharField(max_length=200, verbose_name=_('Nombre de la Sede'))
    url = models.SlugField(max_length=250, default='')
    descripcion = models.TextField(verbose_name=_('Descripción'))
    direccion = models.TextField(verbose_name=_('Dirección'))
    edad_minima = models.IntegerField(verbose_name=_('Edad Minima'))
    principal = models.BooleanField(default=False, verbose_name=_('Principal'))
    cantidad_salon = models.IntegerField(verbose_name=_('Cantidad de Aulas'))
    alumno_salon = models.IntegerField(verbose_name=_('Cantidad de Alumnos'))
    capacidad_alumnos = models.IntegerField(verbose_name=_('Cantidad de Alumnos por Aula'))
    url_video = models.TextField(null=True, blank=True, validators=[URLValidator()], verbose_name=_('url youtube'))
    titulo_video = models.CharField(max_length=200, null=True, blank=True, default='', verbose_name=_('Titulo del video'))
    descripcion_video = models.TextField(null=True, blank=True, default='', verbose_name=_('Descripción del video'))
    celular = models.CharField(max_length=50, null=True, blank=True, verbose_name=_('Teléfono Celular'))
    telefono = models.CharField(max_length=50, null=True, blank=True, verbose_name=_('Teléfono Fijo'))
    correo = models.EmailField(max_length=80, null=True, blank=True, verbose_name=_('Correo'))
    iframe_ubicacion = models.CharField(max_length=300, verbose_name=_('Ubicación Google Maps'))
    alojamiento = models.BooleanField(default=False, verbose_name=_('¿Ofrece alojamiento?'))
    servicios = models.ManyToManyField('services.FacilityBenefits', verbose_name=_('Servicios'))
    categoria = models.ManyToManyField('catalog.Categories', verbose_name=_('Categorías'))  # actualizado
    multimedia = models.ManyToManyField('media.Multimedia')
    banner = models.ForeignKey('media.Multimedia', on_delete=models.PROTECT, verbose_name=_('Banner'), related_name='campus_banner')
    catalogo = models.ForeignKey('media.Multimedia', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Catalogo'), related_name='campus_catalog')
    portada_catalogo = models.ForeignKey('media.Multimedia', null=True, blank=True,  on_delete=models.PROTECT, verbose_name=_('Portada Catálogo'), related_name='campus_catalog_cover')
    video = models.ForeignKey('media.Multimedia', null=True, blank=True,  on_delete=models.PROTECT, verbose_name=_('Video'), related_name='campus_video')
    premios = models.ManyToManyField('media.Multimedia', related_name='campus_awards', verbose_name=_('Premios y Reconocimientos'))
    pais = models.ForeignKey('geography.Countries', on_delete=models.PROTECT, verbose_name=_('Pais'), related_name='campus_country')
    ciudad = models.ForeignKey('geography.Cities', on_delete=models.PROTECT, verbose_name=_('Ciudad'), related_name='campus_city')
    institucion = models.ForeignKey('institutions.Institution', on_delete=models.PROTECT, verbose_name=_('Institución'), related_name='campus_institution')
    estado_carga = models.CharField(max_length=1, default='G', choices=DATA_LOAD_CAMPUS_CHOICES, verbose_name=_('Estado Carga'))
    estatus = models.CharField(max_length=1, default='A',choices=STATUS_CAMPUS_CHOICES, verbose_name=_('Estatus'))
    publicado_sede = models.BooleanField(default=False, verbose_name=_('Publicado'))
    cursos = models.ManyToManyField('courses.Course', through='courses.CampusCourse')
    is_featured = models.BooleanField(default=False, verbose_name=_('Mostrar en carga inicial'))
    campus = models.BooleanField(default=False, verbose_name=_('Es Campus'))
    precios_iguales = models.ForeignKey('institutions.Campus', null=True, blank=True, on_delete=models.PROTECT, related_name='campus_equal_prices')
    clonado_alojamiento = models.BooleanField(default=False, verbose_name=_('Clon de precios en Alojamientos'))
    clonado_recargos = models.BooleanField(default=False, verbose_name=_('Clon de precios en Recargos'))
    clonado_fijos = models.BooleanField(default=False, verbose_name=_('Clon de precios en Costos Fijos'))
    clonado_servicios = models.BooleanField(default=False, verbose_name=_('Clon de precios en Servicios'))
    programas_disponibles = models.TextField(null=True, blank=True, default='', verbose_name=_('Programas Disponibles'))
    costo_aproximado = models.CharField(max_length=255, null=True, blank=True, default='', verbose_name=_('Costo aproximado'))

    def save(self, *args, **kwargs):
        self.url = slugify(self.institucion.nombre[:50] + self.nombre[:200])
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'sedes'
        verbose_name = _('Sede')
        verbose_name_plural = _('Sedes')
        get_latest_by = 'created_at'

class InstitutionUser(BaseModel):
    institution = models.ForeignKey('institutions.Institution', on_delete=models.PROTECT, verbose_name=_('Institución'), related_name='institution_user_institution')
    usuario = models.ForeignKey('core.User', on_delete=models.PROTECT, verbose_name=_('Usuario'), related_name='institution_user_user')
    pais = models.ManyToManyField('geography.Countries', verbose_name=_('Pais'))

    class Meta:
        db_table = 'institucion_usuarios'
        verbose_name = _('Institución Usuario')
        verbose_name_plural = _('Institución Usuarios')

class InstitutionCalendar(SoftDeletionModel):
    nombre = models.CharField(max_length=100, verbose_name=_('Nombre del Calendario'))
    anno = models.CharField(max_length=100, default='', verbose_name=_('Periodo Academico'))
    institucion = models.ManyToManyField('institutions.Institution')
    pais = models.ManyToManyField('geography.Countries', verbose_name=_('Pais'))
    categoria = models.ForeignKey('catalog.Categories', on_delete=models.PROTECT, default=1, verbose_name=_('Categorias'), related_name='calendar_institution_category')

    class Meta:
        db_table = 'institucion_calendario'
        verbose_name = _('Calendario Institucion')
        verbose_name_plural = _('Calendarios Instituciones')

class InstitutionCalendarDetail(BaseModel):
    calendario = models.ForeignKey('institutions.InstitutionCalendar', on_delete=models.CASCADE)
    fecha_inicio = models.DateTimeField(verbose_name=_('Fecha de Inicio'))
    tipo = models.CharField(max_length=1, default='', verbose_name=_('Tipo de Fecha'))

    class Meta:
        db_table = 'calendario_detalle'
        verbose_name = _('Detalle Calendario')
        verbose_name_plural = _('Detalles Calendario')
        get_latest_by = 'id'

class InstitutionSchedule(SoftDeletionModel):
    nombre = models.CharField(max_length=100, verbose_name=_('Nombre del Horario'))
    sede = models.ManyToManyField('institutions.Campus')

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'Institucion_horario'
        verbose_name = _('Horario Institucion')
        verbose_name_plural = _('Horarios Instituciones')

class InstitutionScheduleDetail(BaseModel):
    horario = models.ForeignKey('institutions.InstitutionSchedule', on_delete=models.CASCADE)
    dia = models.IntegerField(default=0, verbose_name=_('Dia de la semana'))

    class Meta:
        db_table = 'horario_detalle'
        verbose_name = _('Detalle Horario')
        verbose_name_plural = _('Detalles Horarios')
        get_latest_by = 'id'

class InstitutionSchedulePeriod(BaseModel):
    horario = models.ForeignKey('institutions.InstitutionScheduleDetail', on_delete=models.PROTECT, verbose_name=_('Horario Detalle'), related_name='institution_schedule_period_period')
    titulo = models.CharField(max_length=100, default='', verbose_name=_('Titulo del horario'))
    hora_inicio = models.CharField(max_length=10, verbose_name=_('Hora de Inicio'))
    hora_fin = models.CharField(max_length=10, verbose_name=_('Hora Fin'))

    class Meta:
        db_table = 'horario_periodos'
        verbose_name = _('Periodo Horario')
        verbose_name_plural = _('Periodos Horarios')
        get_latest_by = 'id'

class InstitutionRating(BaseModel):
    usuario = models.ManyToManyField('core.User')
    user_rating = models.DecimalField(max_digits=2, decimal_places=1)
    rating = models.DecimalField(max_digits=2, decimal_places=1)
    institucion = models.ForeignKey('institutions.Campus', on_delete=models.PROTECT, verbose_name=_('Institución'), related_name='institution_rating_institution')

    class Meta:
        db_table = 'rating_institucion'
        verbose_name = _('Calificación Institución')
        verbose_name_plural = _('Calificaciones de la Institución')

class HeadquartersServicePrice(BaseModel):
    sede = models.ForeignKey('institutions.Campus', on_delete=models.PROTECT, verbose_name=_('Sede'), related_name='headquarters_service_price_campus')
    tipo_servicio = models.ForeignKey('services.CompanyServices', null=True, blank=True, verbose_name=_('Tipo de Servicio'), on_delete=models.PROTECT, related_name='headquarters_service_price_service_type')
    descripcion_precio = models.CharField(max_length=100, null=False, blank=True, verbose_name=_('Descripción del Servicio'))
    precio = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, null=False, blank=True, verbose_name=_('Precio'))

    def __str__(self):
        return self.descripcion_precio

    class Meta:
        db_table = 'precios_servicio_sedes'
        verbose_name = _('Precio Servicio por Sede')
        verbose_name_plural = _('Precios Servicios por Sedes')
        unique_together = ('descripcion_precio', 'sede')