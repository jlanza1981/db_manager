from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify
from core.models import BaseModel, SoftDeletionModel


# NOTA: Fase transicional. managed=False para no generar migraciones hasta retirar legacy en infrastructure.
# Tablas existentes se mantienen vía db_table.

# ---- Institution ----
class Institution(models.Model):
    name = models.CharField(max_length=200, verbose_name=_('Nombre de la Institución'))
    url = models.SlugField(max_length=250, default='', blank=True)
    logo = models.ForeignKey('media.Multimedia', on_delete=models.CASCADE, verbose_name=_('Logo'))
    video = models.ForeignKey('media.Multimedia', null=True, related_name='archivo_video', on_delete=models.SET_NULL, verbose_name=_('Video'))
    url_video = models.TextField(null=True, blank=True, verbose_name=_('url youtube'))
    catalogo = models.ForeignKey('media.Multimedia', null=True, related_name='archivo_catalogo', on_delete=models.SET_NULL, verbose_name=_('Catalogo'))
    descripcion = models.TextField(verbose_name=_('Descripción'))
    terminos = models.TextField(verbose_name=_('Terminos'))
    privado = models.BooleanField(default=True, verbose_name=_('Privado'))
    estado_carga = models.CharField(max_length=1, default='G', verbose_name=_('Estado Carga'))
    estatus = models.CharField(max_length=1, default='A', verbose_name=_('Estatus'))
    publicado = models.BooleanField(default=False, verbose_name=_('Publicado'))

    def save(self, *args, **kwargs):
        self.url = slugify(self.name[:250])
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'institucion'
        managed = False
        verbose_name = _('Institución')
        verbose_name_plural = _('Instituciones')

# ---- Campus / Headquarters (Sedes) ----
class Campus(models.Model):
    name = models.CharField(max_length=200, verbose_name=_('Nombre de la Sede'))
    url = models.SlugField(max_length=250, default='', blank=True)
    descripcion = models.TextField(verbose_name=_('Descripción'))
    direccion = models.TextField(verbose_name=_('Dirección'))
    edad_minima = models.IntegerField(verbose_name=_('Edad Minima'))
    principal = models.BooleanField(default=False, verbose_name=_('Principal'))
    cantidad_salon = models.IntegerField(verbose_name=_('Cantidad de Aulas'))
    alumno_salon = models.IntegerField(verbose_name=_('Cantidad de Alumnos'))
    capacidad_alumnos = models.IntegerField(verbose_name=_('Cantidad de Alumnos por Aula'))
    url_video = models.TextField(null=True, blank=True, verbose_name=_('url youtube'))
    celular = models.CharField(max_length=50, null=True, blank=True, verbose_name=_('Teléfono Celular'))
    telefono = models.CharField(max_length=50, null=True, blank=True, verbose_name=_('Teléfono Fijo'))
    correo = models.EmailField(max_length=80, null=True, blank=True, verbose_name=_('Correo'))
    iframe_ubicacion = models.CharField(max_length=300, verbose_name=_('Ubicación Google Maps'))
    alojamiento = models.BooleanField(default=False, verbose_name=_('¿Ofrece alojamiento?'))
    servicios = models.ManyToManyField('services.FacilityBenefits', verbose_name=_('Servicios'))
    categoria = models.ManyToManyField('catalog.Categories', verbose_name=_('Categorías'))  # actualizado
    multimedia = models.ManyToManyField('media.Multimedia')
    banner = models.ForeignKey('media.Multimedia', related_name='sedes_banner', on_delete=models.PROTECT, verbose_name=_('Banner'))
    catalogo = models.ForeignKey('media.Multimedia', null=True, blank=True, related_name='sedes_catalogo', on_delete=models.SET_NULL, verbose_name=_('Catalogo'))
    portada_catalogo = models.ForeignKey('media.Multimedia', null=True, blank=True, related_name='sedes_portada', on_delete=models.SET_NULL, verbose_name=_('Portada Catálogo'))
    video = models.ForeignKey('media.Multimedia', null=True, blank=True, related_name='sedes_video', on_delete=models.SET_NULL, verbose_name=_('Video'))
    premios = models.ManyToManyField('media.Multimedia', related_name='sedes_premios')
    pais = models.ForeignKey('geography.Countries', on_delete=models.PROTECT, related_name='sedes_paises', verbose_name=_('Pais'))
    ciudad = models.ForeignKey('geography.Cities', on_delete=models.PROTECT, verbose_name=_('Ciudad'))
    institucion = models.ForeignKey('institutions.Institution', on_delete=models.PROTECT, verbose_name=_('Institución'))
    estado_carga = models.CharField(max_length=1, default='G', verbose_name=_('Estado Carga'))
    estatus = models.CharField(max_length=1, default='A', verbose_name=_('Estatus'))
    publicado_sede = models.BooleanField(default=False, verbose_name=_('Publicado'))
    cursos = models.ManyToManyField('courses.Course', through='courses.CampusCourse', related_name='cursos')
    is_featured = models.BooleanField(default=False, verbose_name=_('Mostrar en carga inicial'))
    campus = models.BooleanField(default=False, verbose_name=_('Es Campus'))
    created_at = models.DateTimeField(auto_now_add=True, editable=False, verbose_name=_('Fecha de Creación'))
    update_at = models.DateTimeField(auto_now=True, editable=False, verbose_name=_('Fecha de Actualización'))
    precios_iguales = models.ForeignKey('institutions.Campus', null=True, blank=True, on_delete=models.PROTECT, related_name='campus_precios_iguales')
    clonado_alojamiento = models.BooleanField(default=False, verbose_name=_('Clon de precios en Alojamientos'))
    clonado_recargos = models.BooleanField(default=False, verbose_name=_('Clon de precios en Recargos'))
    clonado_fijos = models.BooleanField(default=False, verbose_name=_('Clon de precios en Costos Fijos'))
    clonado_servicios = models.BooleanField(default=False, verbose_name=_('Clon de precios en Servicios'))
    programas_disponibles = models.TextField(null=True, blank=True, default='', verbose_name=_('Programas Disponibles'))
    costo_aproximado = models.CharField(max_length=255, null=True, blank=True, default='', verbose_name=_('Estado Carga'))

    def save(self, *args, **kwargs):
        # reutiliza institucion+nombre similar a legacy
        inst_name = self.institucion.name if self.institucion_id else ''
        self.url = slugify(inst_name[:50] + self.name[:200])
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'sedes'
        verbose_name = _('Sede')
        verbose_name_plural = _('Sedes')

# ---- Institution Users ----
class InstitutionUser(models.Model):
    institution = models.ForeignKey('institutions.Institution', on_delete=models.PROTECT, verbose_name=_('Institución'))
    user = models.ForeignKey('core.User', on_delete=models.PROTECT, verbose_name=_('Usuario'))
    countries = models.ManyToManyField('geography.Countries', verbose_name=_('Pais'))

    class Meta:
        db_table = 'institucion_usuarios'
        managed = False
        verbose_name = _('Institución Usuario')
        verbose_name_plural = _('Institución Usuarios')

# ---- Calendars ----
class InstitutionCalendar(SoftDeletionModel):
    nombre = models.CharField(max_length=100, verbose_name=_('Nombre del Calendario'))
    anno = models.CharField(max_length=100, default='', verbose_name=_('Periodo Academico'))
    institucion = models.ManyToManyField('institutions.Institution')
    pais = models.ManyToManyField('geography.Countries', verbose_name=_('Pais'))
    categoria = models.ForeignKey('catalog.Categories', on_delete=models.PROTECT, default=1, verbose_name=_('Categorias'))  # actualizado

    class Meta:
        db_table = 'institucion_calendario'
        managed = False
        verbose_name = _('Calendario Institucion')
        verbose_name_plural = _('Calendarios Instituciones')

class InstitutionCalendarDetail(models.Model):
    calendario = models.ForeignKey('institutions.InstitutionCalendar', on_delete=models.CASCADE)
    fecha_inicio = models.DateTimeField(verbose_name=_('Fecha de Inicio'))
    tipo = models.CharField(max_length=1, default='', verbose_name=_('Tipo de Fecha'))

    class Meta:
        db_table = 'calendario_detalle'
        managed = False
        verbose_name = _('Detalle Calendario')
        verbose_name_plural = _('Horarios Calendarios')
        get_latest_by = 'id'

# ---- Schedules ----
class InstitutionSchedule(models.Model):
    name = models.CharField(max_length=100, verbose_name=_('Nombre del Horario'))
    sede = models.ManyToManyField('institutions.Campus')

    class Meta:
        db_table = 'Institucion_horario'
        managed = False
        verbose_name = _('Horario Institucion')
        verbose_name_plural = _('Horarios Instituciones')

class InstitutionScheduleDetail(models.Model):
    horario = models.ForeignKey('institutions.InstitutionSchedule', on_delete=models.CASCADE)
    dia = models.IntegerField(default=0, verbose_name=_('Dia de la semana'))

    class Meta:
        db_table = 'horario_detalle'
        managed = False
        verbose_name = _('Detalle Horario')
        verbose_name_plural = _('Detalles Horarios')

class InstitutionSchedulePeriod(models.Model):
    horario = models.ForeignKey('institutions.InstitutionScheduleDetail', on_delete=models.CASCADE)
    titulo = models.CharField(max_length=100, default='', verbose_name=_('Titulo del horario'))
    hora_inicio = models.CharField(max_length=10, verbose_name=_('Hora de Inicio'))
    hora_fin = models.CharField(max_length=10, verbose_name=_('Hora Fin'))

    class Meta:
        db_table = 'horario_periodos'
        managed = False
        verbose_name = _('Periodo Horario')
        verbose_name_plural = _('Periodos Horarios')

# ---- Ratings ----
class InstitutionRating(models.Model):
    usuario = models.ManyToManyField('core.User')
    user_rating = models.DecimalField(max_digits=2, decimal_places=1)
    rating = models.DecimalField(max_digits=2, decimal_places=1)
    institucion = models.ForeignKey('institutions.Campus', on_delete=models.CASCADE)

    class Meta:
        db_table = 'rating_institucion'
        managed = False
        verbose_name = _('Calificación Institución')
        verbose_name_plural = _('Calificaciones de la Institución')

# ---- Leads / Information (InformacionCursoSede) ----
class CourseHeadquartersInfo(models.Model):
    nombre = models.CharField(max_length=100, verbose_name=_('Nombre'))
    apellido = models.CharField(max_length=100, verbose_name=_('Apellido'))
    promo_code = models.CharField(max_length=50, null=True, blank=True, default='', verbose_name=_('Promo Code'))
    telefono = models.CharField(max_length=20, verbose_name=_('Numero de Teléfono'))
    email = models.EmailField(max_length=80, db_index=True, verbose_name=_('Correo Electronico'))
    pais = models.ForeignKey('geography.Countries', on_delete=models.PROTECT)
    ciudad = models.ForeignKey('geography.Cities', on_delete=models.PROTECT)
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
        managed = False
        verbose_name = _('Información de Cursos y Sedes')
        verbose_name_plural = _('Informaciones de Cursos y Sedes')

# ---- Service Prices ----
class HeadquartersServicePrice(BaseModel):
    sede = models.ForeignKey(
        'institutions.Campus',
        related_name='sede_servicio_precio',
        on_delete=models.PROTECT,
        verbose_name=_('Sede'))
    descripcion_precio = models.CharField(
        max_length=100,
        null=False,
        blank=True,
        verbose_name=_('Descripción del Servicio'))
    precio = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00,
        null=False,
        blank=True,
        verbose_name=_('Precio'))
    tipo_servicio = models.ForeignKey(
        'services.CompanyServices',
        null=True,
        blank=True,
        verbose_name=_('Tipo de Servicio'),
        on_delete=models.PROTECT)

    def __str__(self):
        return self.descripcion_precio

    class Meta:
        db_table = 'precios_servicio_sedes'
        verbose_name = _('Precio Servicio por Sede')
        verbose_name_plural = _('Precios Servicios por Sedes')
        unique_together = ('descripcion_precio', 'sede')
        managed = False

# ---- Recargos ----
class Recargos(models.Model):
    monto = models.DecimalField(max_digits=10, decimal_places=2, null=False, blank=False, verbose_name=_('Monto'))
    mes = models.JSONField(null=False, blank=False, verbose_name=_('Mes'))
    class Meta:
        db_table = 'recargos'
        managed = False
        verbose_name = _('Recargo')
        verbose_name_plural = _('Recargos')

# ---- Proxies legacy ----
class Institucion(Institution):
    class Meta:
        proxy = True
        verbose_name = _('Institución (legacy)')
        verbose_name_plural = _('Instituciones (legacy)')

class Sedes(Campus):
    class Meta:
        proxy = True
        verbose_name = _('Sede (legacy)')
        verbose_name_plural = _('Sedes (legacy)')

class InstitucionUsuarios(InstitutionUser):
    class Meta:
        proxy = True
        verbose_name = _('Institución Usuario (legacy)')
        verbose_name_plural = _('Institución Usuarios (legacy)')

class InstitucionCalendario(InstitutionCalendar):
    class Meta:
        proxy = True
        verbose_name = _('Calendario Institucion (legacy)')
        verbose_name_plural = _('Calendarios Instituciones (legacy)')

class InstitucionCalendarioDetalle(InstitutionCalendarDetail):
    class Meta:
        proxy = True
        verbose_name = _('Detalle Calendario (legacy)')
        verbose_name_plural = _('Horarios Calendarios (legacy)')

class InstitucionHorario(InstitutionSchedule):
    class Meta:
        proxy = True
        verbose_name = _('Horario Institucion (legacy)')
        verbose_name_plural = _('Horarios Instituciones (legacy)')

class InstitucionHorarioDetalle(InstitutionScheduleDetail):
    class Meta:
        proxy = True
        verbose_name = _('Detalle Horario (legacy)')
        verbose_name_plural = _('Detalles Horarios (legacy)')

class InstitucionHorarioPeriodos(InstitutionSchedulePeriod):
    class Meta:
        proxy = True
        verbose_name = _('Periodo Horario (legacy)')
        verbose_name_plural = _('Periodos Horarios (legacy)')

class RatingInstitucion(InstitutionRating):
    class Meta:
        proxy = True
        verbose_name = _('Calificación Institución (legacy)')
        verbose_name_plural = _('Calificaciones de la Institución (legacy)')

class InformacionCursoSede(CourseHeadquartersInfo):
    class Meta:
        proxy = True
        verbose_name = _('Información de Cursos y Sedes (legacy)')
        verbose_name_plural = _('Informaciones de Cursos y Sedes (legacy)')
