from django.db import models
from django.utils.text import slugify
from django.utils.translation import gettext_lazy as _

from core.models import BaseModel, SoftDeletionModel

# Transicional: managed=False; db_table apunta a tablas existentes.
# Reutilizamos SoftDeletionModel solo donde existía (Cursos, Intensidad).

TYPES = (
    ('A', _('Años')),
    ('S', _('Semestres')),
    ('w', _('Semanas'))
)

# --- Core Course Models ----
class Course(SoftDeletionModel):
    STATUS = (('A', _('Activo')), ('I', _('Inactivo')))
    name_es = models.CharField(max_length=60, verbose_name=_('Nombre del curso Español'))
    name_en = models.CharField(max_length=60, null=True, blank=True, default='', verbose_name=_('Nombre del curso en Inglés'))
    url = models.SlugField(max_length=250, default='', blank=True)
    school_url = models.CharField(max_length=300, null=True, blank=True, verbose_name=_('URL de la escuela'))
    descripcion = models.TextField(verbose_name=_('Descripción'))
    title = models.CharField(max_length=60, verbose_name=_('Titulo'))
    categoria = models.ForeignKey('catalog.Category', on_delete=models.CASCADE, verbose_name=_('Curso'))
    intensidad = models.ManyToManyField('courses.Intensity', related_name='curso_intensidad', verbose_name=_('Intensidades'))
    semestres = models.IntegerField(default=0, verbose_name=_('Semestres'))
    requerimiento = models.IntegerField(default=0, verbose_name=_('Requerimiento minimo'))
    credencial = models.ForeignKey('courses.TypesCredentials', null=True, blank=True, default=None, on_delete=models.CASCADE, verbose_name=_('Tipo de Credencial'))
    estatus = models.CharField(max_length=1, choices=STATUS, default='A', verbose_name=_('Estatus'))
    preferencial = models.BooleanField(default=False, verbose_name=_('Preferencial'))
    publicado = models.BooleanField(default=True, verbose_name=_('Publicado'))

    def save(self, *args, **kwargs):
        self.url = slugify(self.name_es[:250])
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name_es

    class Meta:
        db_table = 'cursos'
        managed = False
        verbose_name = _('Curso')
        verbose_name_plural = _('Cursos')

class Intensity(SoftDeletionModel):
    nombre = models.CharField(max_length=60, verbose_name=_('Nombre de la Intensidad'))
    descripcion = models.TextField(null=True, blank=True, verbose_name=_('Descripción de la Intensidad'))
    posicion = models.PositiveIntegerField(default=1, verbose_name=_('Posición'))
    institucion = models.ManyToManyField('institutions.Institution', verbose_name=_('Institución'))
    pais = models.ManyToManyField('geography.Country', verbose_name=_('Pais'))
    url = models.SlugField(max_length=250, default='', blank=True)

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'intensidades'
        managed = False
        verbose_name = _('Intensidad')
        verbose_name_plural = _('Intensidades')

class CampusCourse(models.Model):
    curso = models.ForeignKey('courses.Course', on_delete=models.CASCADE)
    sede = models.ForeignKey('institutions.Campus', on_delete=models.CASCADE)

    class Meta:
        db_table = 'cursos_sedes'
        managed = False
        verbose_name = _('Curso por sede')
        verbose_name_plural = _('Cursos por sedes')

class CampusPrograms(BaseModel):
    curso = models.ForeignKey('courses.Course', on_delete=models.CASCADE)
    sede = models.ForeignKey('institutions.Campus', on_delete=models.CASCADE)
    tipo_programa = models.ForeignKey('courses.TypesPrograms', on_delete=models.PROTECT, null=True)
    duracion = models.IntegerField(blank=False, null=False, verbose_name=_('Duración'))
    tipo_duracion = models.CharField(max_length=1, choices=TYPES, default='A', verbose_name=_('Tipo de Duración'))
    codigo = models.CharField(default='', max_length=30, verbose_name=_('Codigo de Programa'))
    calendario = models.ForeignKey('institutions.InstitutionCalendar', null=True, blank=True, on_delete=models.CASCADE)
    duracion_minima = models.CharField(max_length=50, null=False, blank=False, default='', verbose_name=_('Duracion Mínima'))
    nivel_entrada = models.CharField(max_length=50, null=False, blank=False, default='', verbose_name=_('Nivel de Entrada'))
    idioma = models.CharField(max_length=30, null=False, blank=False, default='', verbose_name=_('Idioma'))
    notas = models.TextField(null=True, blank=True, verbose_name=_('Notas'))
    requisitos = models.TextField(null=True, blank=True, default="", verbose_name=_('Requisitos'))
    precio_nacional = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name=_('Precio Nacional'))
    descuento_nac_porc = models.IntegerField(null=True, blank=True, default=0, verbose_name=_('Porcentaje de Descuento Nacional'))
    descuento_nac_fijo = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0, verbose_name=_('Monto de Descuento Nacional'))
    precio_internacional = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name=_('Precio Internacional'))
    descuento_inter_porc = models.IntegerField(null=True, blank=True, default=0, verbose_name=_('Porcentaje de Descuento Internacional'))
    descuento_inter_fijo = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0, verbose_name=_('Monto de Descuento Internacional'))
    tipo_precio = models.CharField(max_length=1, choices=TYPES, default='A', verbose_name=_('Tipo de Precio'))
    costo_material_nacional = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name=_('Costo Material Nacional'))
    costo_material_internacional = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name=_('Costo Material Internacional'))
    tipo_costo_material_internacional = models.ForeignKey('courses.TypesCostMaterial', null=True, blank=True, on_delete=models.PROTECT)

    class Meta:
        db_table = 'programas_sedes'
        verbose_name = _('Programa Sede')
        verbose_name_plural = _('Programas Sedes')
        get_latest_by = 'id'

class TypesCostMaterial(SoftDeletionModel):
    TIPOS_PRECIOS = (('S', _('Semanal')), ('Q', _('Quincenal')), ('M', _('Mensual')))
    nombre = models.CharField(
        max_length=500, null=False, blank=False, verbose_name=_('Nombre'))
    tipo = models.CharField(
        max_length=1,
        choices=TIPOS_PRECIOS,
        verbose_name=_('Tipo costo material'))

    class Meta:
        db_table = 'tipos_costo_material'
        get_latest_by = 'id'

class TypesPrograms(BaseModel):
    nombre = models.CharField(
        max_length=100,
        null=False,
        blank=False,
        verbose_name=_('Nombre del Tipo'))

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'tipos_programas'
        verbose_name = _('Tipo de Programa')
        verbose_name_plural = _('Tipos de Programas')
        get_latest_by = 'id'

class TypesCredentials(BaseModel):
    nombre = models.CharField(
        max_length=100,
        null=False,
        blank=False,
        verbose_name=_('Nombre de la Credencial'))

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'tipos_credenciales'
        get_latest_by = 'id'

class CampusCourseIntensity(models.Model):
    curso_sede = models.ForeignKey('courses.CampusCourse', on_delete=models.PROTECT)
    intensidad = models.ForeignKey('courses.Intensity', null=True, blank=True, default=None, on_delete=models.PROTECT)
    duracion = models.IntegerField(blank=True, null=True, default=0, verbose_name=_('Duración'))
    calendario = models.ForeignKey('institutions.InstitutionCalendar', null=True, blank=True, on_delete=models.PROTECT)
    horario = models.ForeignKey('institutions.InstitutionSchedule', null=True, blank=True, on_delete=models.PROTECT)
    lecciones_semana = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, default=0.0, verbose_name=_('Lecciones por semana'))
    hora_semana = models.CharField(default=0, max_length=30, verbose_name=_('Horas de clase semanal'))
    costo_material = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name=_('Costo Material'))
    tipo_costo_material = models.ForeignKey('courses.TypesCostMaterial', null=True, blank=True, on_delete=models.PROTECT)

    class Meta:
        db_table = 'cursos_sedes_intensidad'
        managed = False
        verbose_name = _('Curso por Sede e Intensidad')
        verbose_name_plural = _('Cursos por Sedes e Intensidades')

class CoursePrice(models.Model):
    semana1 = models.IntegerField(default=True, null=True, verbose_name=_('Semana 1'))
    semana2 = models.CharField(max_length=2, default=True, null=True, verbose_name=_('Semana 2'))
    monto_lc = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name=_('Monto Total LC'))
    monto_inst = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name=_('Monto Total'))
    descuento_lc = models.IntegerField(default=0, null=True, verbose_name=_('Descuento LC en porcentaje'))
    descuento_lc_fijo = models.IntegerField(default=0, null=True, verbose_name=_('Descuento LC en monto'))
    curso_sede_intensidad = models.ForeignKey('courses.CampusCourseIntensity', null=True, blank=True, on_delete=models.CASCADE)

    class Meta:
        db_table = 'cursos_precio'
        managed = False
        verbose_name = _('Precio por curso')
        verbose_name_plural = _('Precios por cursos')

class CoursePriceCountry(models.Model):
    curso_precio = models.ForeignKey('courses.CoursePrice', null=True, blank=True, on_delete=models.CASCADE)
    pais = models.ForeignKey('geography.Country', on_delete=models.CASCADE)

    class Meta:
        db_table = 'precios_paises'
        managed = False
        verbose_name = _('Precio por curso y pais')
        verbose_name_plural = _('Precios por cursos y paises')

class CoursePrerequisite(models.Model):
    curso = models.ForeignKey('courses.Course', related_name='curso', on_delete=models.PROTECT)
    prelado_por = models.ForeignKey('courses.Course', related_name='prelado_por', on_delete=models.PROTECT)

    class Meta:
        db_table = 'curso_prelacion'
        managed = False

class IntensityPrerequisite(models.Model):
    intensidad = models.ForeignKey('courses.Intensity', related_name='intensidad', on_delete=models.PROTECT)
    prelado_por = models.ForeignKey('courses.Intensity', related_name='prelado_por', on_delete=models.PROTECT)

    class Meta:
        db_table = 'intensidad_prelacion'
        get_latest_by = 'id'
        managed = False

class WeekRange(models.Model):
    id_grupo = models.IntegerField(default=0, verbose_name=_('Id de Grupo'))
    semana1 = models.IntegerField(default=True, null=True, verbose_name=_('Semana 1'))
    semana2 = models.CharField(max_length=2, default=True, null=True, verbose_name=_('Semana 2'))

    class Meta:
        db_table = 'rangos_semanas'
        managed = False
        verbose_name = _('Rangos de Semanas')
        verbose_name_plural = _('Rangos de Semanas')

# Proxy legacy requerido por infrastructure

class MaterialSupportCourse(BaseModel):
    material = models.ForeignKey('courses.MaterialSupport', on_delete=models.CASCADE)
    curso_sede_intensidad = models.ForeignKey('courses.CampusCourseIntensity', null=True, blank=True, on_delete=models.PROTECT)

    class Meta:
        db_table = 'cursos_material'
        verbose_name = _('Cursos Material')
        verbose_name_plural = _('Cursos Materiales')
        get_latest_by = 'id'

class MaterialSupport(BaseModel):
    material_apoyo = models.CharField(
        max_length=100,
        null=False,
        blank=False,
        verbose_name=_('Material de Apoyo'))


    def __str__(self):
        return self.material_apoyo

    class Meta:
        db_table = 'material_apoyo'
        verbose_name = _('Material de Apoyo')
        verbose_name_plural = _('Materiales de Apoyo')
        get_latest_by = 'id'

# ---- Proxies legacy ----
class Cursos_material(MaterialSupportCourse):
    class Meta:
        proxy = True
        verbose_name = _('Cursos Material (legacy)')
        verbose_name_plural = _('Cursos Materiales (legacy)')

class MaterialApoyo(MaterialSupport):
    class Meta:
        proxy = True
        verbose_name = _('Material de Apoyo (legacy)')
        verbose_name_plural = _('Materiales de Apoyo (legacy)')

class Cursos(Course):
    class Meta:
        proxy = True
        verbose_name = _('Curso (legacy)')
        verbose_name_plural = _('Cursos (legacy)')

class Intensidad(Intensity):
    class Meta:
        proxy = True
        verbose_name = _('Intensidad (legacy)')
        verbose_name_plural = _('Intensidades (legacy)')

class CursosSedes(CampusCourse):
    class Meta:
        proxy = True
        verbose_name = _('Curso por sede (legacy)')
        verbose_name_plural = _('Cursos por sedes (legacy)')

class CursosSedesIntensidad(CampusCourseIntensity):
    class Meta:
        proxy = True
        verbose_name = _('Curso por Sede e Intensidad (legacy)')
        verbose_name_plural = _('Cursos por Sedes e Intensidades (legacy)')

class CursoPrecio(CoursePrice):
    class Meta:
        proxy = True
        verbose_name = _('Precio por curso (legacy)')
        verbose_name_plural = _('Precios por cursos (legacy)')

class Curso_precio_paises(CoursePriceCountry):
    class Meta:
        proxy = True
        verbose_name = _('Precio por curso y pais (legacy)')
        verbose_name_plural = _('Precios por cursos y paises (legacy)')

class CursoPrelacion(CoursePrerequisite):
    class Meta:
        proxy = True

class IntensidadPrelacion(IntensityPrerequisite):
    class Meta:
        proxy = True

class RangosSemanas(WeekRange):
    class Meta:
        proxy = True
        verbose_name = _('Rangos de Semanas (legacy)')
        verbose_name_plural = _('Rangos de Semanas (legacy)')
