from django.db import models
from django.utils.text import slugify
from django.utils.translation import gettext_lazy as _

from core.models import BaseModel, SoftDeletionModel
from share.choices.courses import TYPES_DURATION_CHOICES, PRICE_TYPES_CHOICES, COURSE_STATUS_CHOICES

class Course(SoftDeletionModel):
    nombre = models.CharField(max_length=60, verbose_name=_('Nombre del curso Español'))
    nombre_ingles = models.CharField(max_length=60, null=True, blank=True, default='', verbose_name=_('Nombre del curso en Inglés'))
    url = models.SlugField(max_length=250, default='')
    ruta_escuela = models.CharField(max_length=300, null=True, blank=True, verbose_name=_('URL de la escuela'))
    descripcion = models.TextField(verbose_name=_('Descripción'))
    titulo = models.CharField(max_length=60, verbose_name=_('Titulo'))
    categoria = models.ForeignKey('catalog.Categories', on_delete=models.PROTECT, verbose_name=_('Curso'), related_name='course_category')
    intensidad = models.ManyToManyField('courses.Intensity', verbose_name=_('Intensidades'), related_name='course_intensity')
    credencial = models.ForeignKey('careers.TypesCredentials', null=True, blank=True, default=None, on_delete=models.PROTECT, verbose_name=_('Tipo de Credencial'), related_name='course_credential')
    semestres = models.IntegerField(default=0, verbose_name=_('Semestres'))
    requerimiento = models.IntegerField(default=0, verbose_name=_('Requerimiento minimo'))
    estatus = models.CharField(max_length=1, choices=COURSE_STATUS_CHOICES, default='A', verbose_name=_('Estatus'))
    preferencial = models.BooleanField(default=False, verbose_name=_('Preferencial'))
    publicado = models.BooleanField(default=True, verbose_name=_('Publicado'))

    def save(self, *args, **kwargs):
        self.url = slugify(self.nombre[:250])
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'cursos'
        verbose_name = _('Curso')
        verbose_name_plural = _('Cursos')
        get_latest_by = 'created_at'

class Intensity(SoftDeletionModel):
    nombre = models.CharField(max_length=60, verbose_name=_('Nombre de la Intensidad'))
    descripcion = models.TextField(null=True, blank=True, verbose_name=_('Descripción de la Intensidad'))
    posicion = models.PositiveIntegerField(default=1, verbose_name=_('Posición'))
    institucion = models.ManyToManyField('institutions.Institution', verbose_name=_('Institución'))
    pais = models.ManyToManyField('geography.Countries', verbose_name=_('Pais'))
    url = models.SlugField(max_length=250, default='')

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'intensidades'
        verbose_name = _('Intensidad')
        verbose_name_plural = _('Intensidades')
        get_latest_by = 'created_at'

class CampusCourse(models.Model):
    curso = models.ForeignKey('courses.Course', on_delete=models.PROTECT)
    sede = models.ForeignKey('institutions.Campus', on_delete=models.PROTECT)

    class Meta:
        db_table = 'cursos_sedes'
        verbose_name = _('Curso por sede')
        verbose_name_plural = _('Cursos por sedes')
        get_latest_by = 'id'

class CampusPrograms(BaseModel):
    curso = models.ForeignKey('courses.Course', on_delete=models.PROTECT, related_name='campus_programs_course')
    sede = models.ForeignKey('institutions.Campus', on_delete=models.PROTECT, related_name='campus_programs_campus')
    tipo_programa = models.ForeignKey('courses.TypesPrograms', on_delete=models.PROTECT, null=True, verbose_name=_('Tipo de Programa'), related_name='campus_programs_type_program')
    calendario = models.ForeignKey('institutions.InstitutionCalendar', null=True, blank=True, on_delete=models.PROTECT, related_name='campus_programs_calendar')
    tipo_costo_material_internacional = models.ForeignKey('courses.TypesCostMaterial', null=True, blank=True, on_delete=models.PROTECT, related_name='campus_programs_type_cost_material_international', verbose_name=_('Tipo Costo Material Internacional'))
    duracion = models.IntegerField(blank=False, null=False, verbose_name=_('Duración'))
    tipo_duracion = models.CharField(max_length=1, choices=TYPES_DURATION_CHOICES, default='A', verbose_name=_('Tipo de Duración'))
    codigo = models.CharField(default='', max_length=30, verbose_name=_('Codigo de Programa'))
    duracion_minima = models.CharField(max_length=50, default='', verbose_name=_('Duracion Mínima'))
    nivel_entrada = models.CharField(max_length=50, default='', verbose_name=_('Nivel de Entrada'))
    idioma = models.CharField(max_length=30, default='', verbose_name=_('Idioma'))
    notas = models.TextField(null=True, blank=True, verbose_name=_('Notas'))
    requisitos = models.TextField(null=True, blank=True, default="", verbose_name=_('Requisitos'))
    precio_nacional = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name=_('Precio Nacional'))
    descuento_nac_porc = models.IntegerField(null=True, blank=True, default=0, verbose_name=_('Porcentaje de Descuento Nacional'))
    descuento_nac_fijo = models.DecimalField(null=True, blank=True, max_digits=10, decimal_places=2, default=0.0, verbose_name=_('Monto de Descuento Nacional'))
    precio_internacional = models.DecimalField(null=True, blank=True, max_digits=10, decimal_places=2, verbose_name=_('Precio Internacional'))
    descuento_inter_porc = models.IntegerField(null=True, blank=True, default=0, verbose_name=_('Porcentaje de Descuento Internacional'))
    descuento_inter_fijo = models.DecimalField(null=True, blank=True, max_digits=10, decimal_places=2, default=0.0, verbose_name=_('Monto de Descuento Internacional'))
    tipo_precio = models.CharField(max_length=1, choices=TYPES_DURATION_CHOICES, default='A', verbose_name=_('Tipo de Precio'))
    costo_material_nacional = models.DecimalField(null=True, blank=True, max_digits=10, decimal_places=2, verbose_name=_('Costo Material Nacional'))
    costo_material_internacional = models.DecimalField(null=True, blank=True, max_digits=10, decimal_places=2, verbose_name=_('Costo Material Internacional'))

    class Meta:
        db_table = 'programas_sedes'
        verbose_name = _('Programa Sede')
        verbose_name_plural = _('Programas Sedes')
        get_latest_by = 'id'

class TypesCostMaterial(SoftDeletionModel):
    nombre = models.CharField(max_length=500, null=False, blank=False, verbose_name=_('Nombre'))
    tipo = models.CharField(max_length=1, choices=PRICE_TYPES_CHOICES, verbose_name=_('Tipo costo material'))

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'tipos_costo_material'
        verbose_name = _('tipo costo material')
        verbose_name_plural = _('Tipos costo material')
        get_latest_by = 'id'

class TypesPrograms(BaseModel):
    nombre = models.CharField(max_length=100, verbose_name=_('Nombre del Tipo'))

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'tipos_programas'
        verbose_name = _('Tipo de Programa')
        verbose_name_plural = _('Tipos de Programas')
        get_latest_by = 'id'

class CampusCourseIntensity(models.Model):
    curso_sede = models.ForeignKey('courses.CampusCourse', on_delete=models.PROTECT, verbose_name=_('Curso por Sede'), related_name='campus_course_intensity_campus_course')
    intensidad = models.ForeignKey('courses.Intensity', null=True, blank=True, default=None, on_delete=models.PROTECT, verbose_name=_('Intensidad'), related_name='campus_course_intensity_intensity')
    calendario = models.ForeignKey('institutions.InstitutionCalendar', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Calendario'), related_name='campus_course_intensity_calendar')
    horario = models.ForeignKey('institutions.InstitutionSchedule', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Horario'), related_name='campus_course_intensity_schedule')
    tipo_costo_material = models.ForeignKey('courses.TypesCostMaterial', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Tipo Costo Material'), related_name='campus_course_intensity_type_cost_material')
    duracion = models.IntegerField(blank=True, null=True, default=0, verbose_name=_('Duración'))
    lecciones_semana = models.DecimalField( null=True, blank=True, max_digits=10, decimal_places=2,default=0.0, verbose_name=_('Lecciones por semana'))
    hora_semana = models.CharField(default=0, max_length=30, verbose_name=_('Horas de clase semanal'))
    costo_material = models.DecimalField(null=True, blank=True, max_digits=10, decimal_places=2, verbose_name=_('Costo Material'))

    class Meta:
        db_table = 'cursos_sedes_intensidad'
        verbose_name = _('Curso por Sede e Intensidad')
        verbose_name_plural = _('Cursos por Sedes e Intensidades')

class CoursePrice(models.Model):
    semana1 = models.IntegerField(default=True, null=True, verbose_name=_('Semana 1'))
    semana2 = models.CharField(default=True, null=True, max_length=2, verbose_name=_('Semana 2'))
    monto_lc = models.DecimalField(null=True, blank=True, max_digits=10, decimal_places=2, verbose_name=_('Monto Total LC'))
    monto_inst = models.DecimalField(null=True, blank=True, max_digits=10, decimal_places=2, verbose_name=_('Monto Total'))
    descuento_lc = models.IntegerField(default=0, null=True, verbose_name=_('Descuento LC en porcentaje'))
    descuento_lc_fijo = models.IntegerField(default=0, null=True, verbose_name=_('Descuento LC en monto'))
    curso_sede_intensidad = models.ForeignKey('courses.CampusCourseIntensity', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Curso por Sede e Intensidad'), related_name='course_price_campus_course_intensity')

    class Meta:
        db_table = 'cursos_precio'
        verbose_name = _('Precio por curso')
        verbose_name_plural = _('Precios por cursos')
        get_latest_by = 'id'

class CoursePriceCountry(models.Model):
    curso_precio = models.ForeignKey('courses.CoursePrice', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Curso por Precio'), related_name='course_price_country_course_price')
    pais = models.ForeignKey('geography.Countries', on_delete=models.PROTECT, verbose_name=_('País'), related_name='course_price_country_country')

    class Meta:
        db_table = 'precios_paises'
        verbose_name = _('Precio por curso y pais')
        verbose_name_plural = _('Precios por cursos y paises')
        get_latest_by = 'id'

class CoursePrerequisite(models.Model):
    curso = models.ForeignKey('courses.Course', on_delete=models.PROTECT, related_name='course_prerequisite_course', verbose_name=_('Curso'))
    prelado_por = models.ForeignKey('courses.Course', on_delete=models.PROTECT, related_name='course_prerequisite_prerequisite_by', verbose_name=_('Prelado por'))

    class Meta:
        db_table = 'curso_prelacion'
        verbose_name = _('Curso que no permite avanzar')
        verbose_name_plural = _('Cursos que no permite avanzar')

class IntensityPrerequisite(models.Model):
    intensidad = models.ForeignKey('courses.Intensity', on_delete=models.PROTECT, related_name='intensity_prerequisite_intensity', verbose_name=_('Intensidad'))
    prelado_por = models.ForeignKey('courses.Intensity', on_delete=models.PROTECT, related_name='intensity_prerequisite_prerequisite_by', verbose_name=_('Prelado por'))

    class Meta:
        db_table = 'intensidad_prelacion'
        verbose_name = _('Intensidad que no permite avanzar')
        verbose_name_plural = _('Intensidades que no permite avanzar')
        get_latest_by = 'id'

class WeekRange(models.Model):
    id_grupo = models.IntegerField(default=0, verbose_name=_('Id de Grupo'))
    semana1 = models.IntegerField(default=True, null=True, verbose_name=_('Semana 1'))
    semana2 = models.CharField(max_length=2, default=True, null=True, verbose_name=_('Semana 2'))

    class Meta:
        db_table = 'rangos_semanas'
        verbose_name = _('Rango de Semanas')
        verbose_name_plural = _('Rangos de Semanas')

class MaterialSupportCourse(BaseModel):
    material = models.ForeignKey('courses.MaterialSupport', on_delete=models.PROTECT, verbose_name=_('Material de Apoyo'), related_name='material_support_course_material')
    curso_sede_intensidad = models.ForeignKey('courses.CampusCourseIntensity', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Curso por Sede e Intensidad'), related_name='material_support_course_campus_course_intensity')

    class Meta:
        db_table = 'cursos_material'
        verbose_name = _('Cursos Material')
        verbose_name_plural = _('Cursos Materiales')
        get_latest_by = 'id'

class MaterialSupport(BaseModel):
    material_apoyo = models.CharField(max_length=100, verbose_name=_('Material de Apoyo'))

    def __str__(self):
        return self.material_apoyo

    class Meta:
        db_table = 'material_apoyo'
        verbose_name = _('Material de Apoyo')
        verbose_name_plural = _('Materiales de Apoyo')
        get_latest_by = 'id'