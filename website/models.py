from django.db import models
from django.utils.translation import gettext_lazy as _
from social_core.utils import slugify

# Base y utilidades
from core.models import SoftDeletionModel, BaseModel
from media.models import Multimedia
from geography.models import Paises, Ciudades
from share.pathAndRename import path_and_rename

# Helper upload
def testimonial_upload_to(instance, filename):
    return path_and_rename('testimonios', filename)

# NOTA DE MIGRACION:
# Modelos movidos desde infrastructure.models.* a website.models.
# Para evitar conflictos de migraciones (tablas ya existentes) => managed = False.
# Se renombran los modelos a inglés manteniendo db_table original.

class Section(BaseModel):
    nombre = models.CharField(max_length=100, null=False, blank=False, verbose_name=_('Nombre de Sección'))

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'secciones'
        verbose_name = _('Sección')
        verbose_name_plural = _('Secciones')
        managed = False

TIPO_BANNER = (
    ('P', _('Principal')),
    ('S', _('Promocional'))
)

class Banner(BaseModel):
    def rename_archivo(self, filename):
        return path_and_rename("banners", filename)

    multimedia = models.ManyToManyField(Multimedia, through='BannerMultimedia')
    multimedia_movil = models.ManyToManyField(Multimedia, through='BannerMultimediaMobile', related_name='movil')
    tipo = models.CharField(max_length=1, null=False, blank=True, default='P', choices=TIPO_BANNER, verbose_name=_('Tipo de Banner'))
    fecha_inicio = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Inicio'))
    fecha_final = models.DateField(null=True, blank=True, verbose_name=_('Fecha Final'))

    def __str__(self):
        return getattr(self, 'titulo', f"Banner {self.pk}")

    class Meta:
        db_table = 'banners'
        verbose_name = _('Banner')
        verbose_name_plural = _('Banners')
        managed = False

class BannerMultimedia(SoftDeletionModel):
    banner = models.ForeignKey(Banner, related_name='banner', on_delete=models.CASCADE)
    multimedia = models.ForeignKey(Multimedia, related_name='multimedia', on_delete=models.CASCADE)
    posicion = models.PositiveIntegerField(null=False, blank=False, default=1, verbose_name=_('Posición'))
    titulo = models.CharField(max_length=500, null=True, blank=True, verbose_name=_('Titulo'))
    subtitulo = models.CharField(max_length=500, null=True, blank=True, verbose_name=_('Subtitulo'))
    url_video = models.URLField(max_length=300, null=True, blank=True, default="", verbose_name=_('URL del video de youtube'))
    url_enlace = models.URLField(max_length=500, null=True, blank=True, default="", verbose_name=_('URL Pagina'))

    class Meta:
        db_table = 'banners_multimedia'
        managed = False

class BannerMultimediaMobile(SoftDeletionModel):
    banner = models.ForeignKey(Banner, related_name='banner_movil', on_delete=models.CASCADE)
    multimedia = models.ForeignKey(Multimedia, related_name='multimedia_movil', on_delete=models.CASCADE)
    posicion = models.PositiveIntegerField(null=False, blank=False, default=1, verbose_name=_('Posición'))
    titulo = models.CharField(max_length=500, null=True, blank=True, verbose_name=_('Titulo'))
    url_enlace = models.URLField(max_length=500, null=True, blank=True, default="", verbose_name=_('URL Pagina'))

    class Meta:
        db_table = 'banners_multimedia_movil'
        verbose_name = _('Banners Multimedia Movil')
        verbose_name_plural = _('Banners Multimedia Movil')
        managed = False

class BannerSection(BaseModel):
    TIPO = (('P', _('Principal')), ('S', _('Promocional')))
    banners = models.ForeignKey(Banner, related_name='banners', on_delete=models.CASCADE)
    pais_seccion = models.ForeignKey(Paises, related_name='pais_seccion', verbose_name=_('País'), on_delete=models.PROTECT)
    seccion = models.ForeignKey(Section, related_name='secciones', verbose_name=_('Sección de la Pagina'), on_delete=models.PROTECT)
    tipo = models.CharField(max_length=1, null=False, blank=True, default='P', choices=TIPO, verbose_name=_('Tipo de Banner'))

    class Meta:
        db_table = 'banners_pais_seccion'
        verbose_name = _('Banners por Pais y Sección')
        verbose_name_plural = _('Banners por Paises y Secciones')
        unique_together = (('pais_seccion', 'seccion'), )
        managed = False



class SeoText(BaseModel):
    titulo = models.CharField(max_length=250, null=False, blank=False, verbose_name=_('Titulo'))
    codigo_google = models.CharField(max_length=20, null=False, blank=False, verbose_name=_('Codigo Google Analitics'))
    verificacion_google = models.CharField(max_length=50, null=False, blank=False, default='', verbose_name=_('Codigo de Verificación Google'))
    codigo_google4 = models.CharField(max_length=20, null=True, blank=True, verbose_name=_('Codigo Google Analitics 4'))
    verificacion_google4 = models.CharField(max_length=50, null=True, blank=True, default='', verbose_name=_('Codigo de Verificación Google Analitics 4'))
    descripcion = models.TextField(null=False, blank=False, default='', verbose_name=_('Descripción'))
    keywords = models.TextField(null=False, blank=False, default='', verbose_name=_('Keywords'))
    h1 = models.TextField(null=True, blank=True, verbose_name=_('Texto H1'))
    h2 = models.TextField(null=True, blank=True, verbose_name=_('Texto H2'))
    pais = models.ManyToManyField(Paises, verbose_name=_('Paises'))
    seccion = models.ManyToManyField(Section, verbose_name=_('Secciones de la Página'))

    def __str__(self):
        return str(self.titulo)

    class Meta:
        db_table = 'seo_textos'
        verbose_name = _('Texto SEO')
        verbose_name_plural = _('Textos SEO')
        managed = False

class Suggestion(BaseModel):
    nombre = models.CharField(max_length=100, null=False, blank=False, verbose_name=_('Nombre'))
    apellido = models.CharField(max_length=100, null=False, blank=False, verbose_name=_('Apellido'))
    telefono = models.CharField(max_length=20, null=False, blank=False, verbose_name=_('Numero de Teléfono'))
    email = models.EmailField(max_length=80, null=False, blank=False, db_index=True, verbose_name=_('Correo Electronico'))
    direccion = models.TextField(null=False, blank=False, verbose_name=_('Dirección'))
    pais = models.ForeignKey(Paises, null=False, blank=False, on_delete=models.PROTECT)
    ciudad = models.ForeignKey(Ciudades, on_delete=models.CASCADE)
    descripcion = models.TextField(null=False, blank=False, verbose_name=_('Descripción'))
    respondido = models.BooleanField(blank=True, default=False, verbose_name=_('Respondido'))

    def __str__(self):
        return self.descripcion

    class Meta:
        db_table = 'sugerencias'
        verbose_name = _('Sugerencia')
        verbose_name_plural = _('Sugerencias')
        managed = False

class CoursesInUserFolder(BaseModel):
    usuario = models.ForeignKey('core.User', on_delete=models.CASCADE)
    curso = models.ForeignKey('courses.CampusCourse', on_delete=models.CASCADE, null=True, blank=True)
    intensidad = models.ForeignKey('courses.Intensity', on_delete=models.CASCADE, null=True, blank=True, default=None)
    programa = models.ForeignKey('courses.CampusPrograms', on_delete=models.CASCADE, null=True, blank=True, default=None)

    class Meta:
        db_table = 'carpeta_cursos_usuarios'
        verbose_name = _('Curso en la carpeta del usuario')
        verbose_name_plural = _('Cursos en la carpeta del usuario')
TYPE_CATEGORY = (
    ('I', _('Idiomas')), ('S', _('College')),
    ('U', _('Bachillerato')),
     ('C', _('Campamentos'))
)
class CategoryDetail(SoftDeletionModel):
    tipo = models.CharField(max_length=1, null=False, blank=True, db_index=True, unique=True, choices=TYPE_CATEGORY)
    titulo = models.CharField(max_length=200, null=False, blank=False, verbose_name=_('Titulo'))
    subtitulo = models.CharField(max_length=200, null=True, blank=True, verbose_name=_('Subtitulo'))
    descripcion = models.TextField(null=False, blank=False, verbose_name=_('Descripción'))
    multimedia = models.ManyToManyField('media.Multimedia')
    portada = models.ForeignKey('media.Multimedia', related_name='portada_catalogo', blank=True, null=True,on_delete=models.SET_NULL)
    catalogo = models.ForeignKey('media.Multimedia', related_name='catalogo', blank=True, null=True,on_delete=models.SET_NULL)

    def __str__(self):
        return self.titulo

    class Meta:
        db_table = 'detalle_categorias'
        verbose_name = _('Detalle de Categoria')
        verbose_name_plural = _('Detalles de Categorias')

class DetailCategoryRequirements(BaseModel):
    detalle = models.ForeignKey('website.CategoryDetail', on_delete=models.CASCADE)
    titulo = models.CharField(max_length=200, null=False, blank=False, verbose_name=_('Titulo'))
    descripcion = models.TextField(null=False, blank=False, verbose_name=_('Descripción'))
    imagen = models.ForeignKey(Multimedia, null=True, on_delete=models.CASCADE)

    class Meta:
        db_table = 'detalle_categorias_requisitos'
        verbose_name = _('Requisito de Detalle de Categoria')
        verbose_name_plural = _('Requisitos de Detalles de Categorias')

class VideosDetailCategory(BaseModel):
    detalle = models.ForeignKey('website.CategoryDetail', on_delete=models.PROTECT)
    url_video = models.URLField(max_length=300, null=True, blank=True, default="", verbose_name=_('URL del video'))

    class Meta:
        db_table = 'detalle_categorias_videos'
        verbose_name = _('Requisito de Detalle de Categoria')
        verbose_name_plural = _('Requisitos de Detalles de Categorias')

class CountriesImages(BaseModel):
    pais = models.ForeignKey('geography.Country', verbose_name=_('País'),on_delete=models.CASCADE)
    multimedia = models.ForeignKey('media.Multimedia', verbose_name=_('Imagen'),on_delete=models.CASCADE)

    def save(self, *args, **kwargs):
        id_pais = self.pais.id
        data_pais = Paises.objects.get(id=id_pais)
        self.url = slugify(data_pais.pais)
        super(CountriesImages, self).save(*args, **kwargs)

    def __str__(self):
        return self.pais.pais

    class Meta:
        db_table = 'paises_imagen'
        unique_together = (
            ('pais'),
            ('multimedia'),
        )
class CountriesImagesSection(models.Model):
    pais_imagen = models.ForeignKey('website.CountriesImages', on_delete=models.CASCADE)
    seccion = models.ForeignKey('website.Section',on_delete=models.CASCADE)

    class Meta:
        db_table = 'paises_imagen_seccion'
        verbose_name = _('Imagen de Paises por Seccion')
        verbose_name_plural = _('Imagenes de Paises por Secciones')

class StudyWork(BaseModel):

    pais = models.ManyToManyField('geography.Country')
    titulo = models.CharField(
        max_length=200, null=False, blank=False, verbose_name=_('Titulo'))
    descripcion = models.TextField(
        null=False, blank=False, verbose_name=_('Descripción'))
    multimedia = models.ManyToManyField('media.Multimedia')
    default = models.BooleanField(
        default=False, verbose_name=_('Speech de venta por defecto?'))


    def __str__(self):
        return self.titulo

    class Meta:
        db_table = 'estudia_trabaja'
        verbose_name = _('Estudia Trabaja')
        verbose_name_plural = _('Estudia Trabaja')

class StudyWorkCountry(SoftDeletionModel):
    url = models.SlugField(max_length=255, null=False, blank=False)
    imagen = models.ForeignKey('media.Multimedia', on_delete=models.CASCADE)
    descripcion_pais = models.TextField(null=False, blank=False, verbose_name=_('Descripción'))
    pais = models.ForeignKey('geography.Country', related_name='pais_pais', on_delete=models.CASCADE)


    def save(self, *args, **kwargs):
        self.url = '{0}-{1}'.format(
            slugify(self.descripcion_pais[:250]), self.pk)
        super(StudyWorkCountry, self).save(*args, **kwargs)


    def __str__(self):
        return self.descripcion_pais

    class Meta:
        db_table = 'estudia_trabaja_paises'
        verbose_name = _('Estudia Trabaja Pais')
        verbose_name_plural = _('Estudia Trabaja Pais')

class OfficeTelephones(BaseModel):
    oficina = models.ForeignKey('website.Offices', null=False, blank=False, on_delete=models.CASCADE)
    numero = models.CharField( max_length=20, null=False, blank=False, verbose_name=_('Numero'))

    def __str__(self):
        return self.numero

    class Meta:
        db_table = 'oficinas_telefonos'
        verbose_name = _('Telefono de oficina')
        verbose_name_plural = _('Telefonos de oficinas')

# === Contenido Web (migrados desde infrastructure) ===
class WhoWeAre(BaseModel):
    titulo = models.CharField(max_length=100, verbose_name=_('Titulo'))
    vision = models.TextField(verbose_name=_('Visión'))
    mision = models.TextField(verbose_name=_('Misión'))
    resena = models.TextField(verbose_name=_('Reseña'))
    quienes_somos = models.TextField(default='', blank=True, verbose_name=_('Quienes Somos'))
    multimedia = models.ManyToManyField('media.Multimedia')
    def __str__(self):
        return self.titulo
    class Meta:
        db_table = 'quienes_somos'
        managed = False
        verbose_name = _('Quienes Somos')
        verbose_name_plural = _('Quienes Somos')

class Testimonials(SoftDeletionModel):
    pais = models.ForeignKey('geography.Country', default='CAN', on_delete=models.CASCADE, verbose_name=_('Pais de Residencia'))
    secciones = models.ForeignKey('website.Section', null=True, blank=True, on_delete=models.CASCADE, verbose_name=_('Secciones de la Pagina'))
    nombre = models.CharField(max_length=100, verbose_name=_('Nombre'))
    apellido = models.CharField(max_length=100, verbose_name=_('Apellido'))
    email = models.EmailField(max_length=80, null=True, blank=True, verbose_name=_('Correo Electronico'))
    testimonial = models.TextField(null=True, blank=True, verbose_name=_('Testimonio'))
    archivo = models.FileField(null=True, blank=True, upload_to=testimonial_upload_to, verbose_name=_('Archivo'))
    url_video = models.URLField(max_length=300, null=True, blank=True, default="", verbose_name=_('URL del video de youtube'))
    def __str__(self):
        return self.nombre
    class Meta:
        db_table = 'testimonios'
        managed = False
        verbose_name = _('Testimonio')
        verbose_name_plural = _('Testimonios')

class SocialResponsibility(BaseModel):
    pais = models.ManyToManyField('geography.Country')
    titulo = models.CharField(max_length=100, verbose_name=_('Titulo'))
    multimedia = models.ManyToManyField('media.Multimedia')
    descripcion = models.TextField(verbose_name=_('Descripción'))
    def __str__(self):
        return self.titulo
    class Meta:
        db_table = 'responsabilidad_social'
        managed = False
        verbose_name = _('Responsabilidad Social')
        verbose_name_plural = _('Responsabilidades Sociales')

# Proxies legacy (nombres en español)
class QuienesSomos(WhoWeAre):
    class Meta:
        proxy = True
        verbose_name = _('Quienes Somos (legacy)')
        verbose_name_plural = _('Quienes Somos (legacy)')
class Testimonios(Testimonials):
    class Meta:
        proxy = True
        verbose_name = _('Testimonio (legacy)')
        verbose_name_plural = _('Testimonios (legacy)')
class ResponsabilidadSocial(SocialResponsibility):
    class Meta:
        proxy = True
        verbose_name = _('Responsabilidad Social (legacy)')
        verbose_name_plural = _('Responsabilidades Sociales (legacy)')

# === Nuevos modelos migrados: Agradecimientos y Preguntas Frecuentes ===
class Gratitude(BaseModel):
    pais = models.ManyToManyField('geography.Country')
    titulo = models.CharField(max_length=100, verbose_name=_('Titulo'))
    descripcion = models.TextField(verbose_name=_('Descripción'))
    multimedia = models.ManyToManyField('media.Multimedia')
    def __str__(self):
        return self.titulo
    class Meta:
        db_table = 'agradecimientos'
        managed = False
        verbose_name = _('Agradecimiento')
        verbose_name_plural = _('Agradecimientos')

class FrequentlyAskedQuestion(BaseModel):
    secciones = models.ForeignKey('website.Section', null=True, blank=True, on_delete=models.CASCADE, verbose_name=_('Sección de la Pagina'))
    pregunta = models.CharField(max_length=100, unique=True, verbose_name=_('Pregunta'))
    respuesta = models.TextField(null=True, blank=True, verbose_name=_('Respuesta'))
    multimedia = models.ManyToManyField('media.Multimedia')
    def __str__(self):
        return self.pregunta
    class Meta:
        db_table = 'preguntas_frecuentes'
        managed = False
        verbose_name = _('Pregunta Frecuente')
        verbose_name_plural = _('Preguntas Frecuentes')

# Proxies legacy
class Agradecimientos(Gratitude):
    class Meta:
        proxy = True
        verbose_name = _('Agradecimiento (legacy)')
        verbose_name_plural = _('Agradecimientos (legacy)')
class PreguntasFrecuentes(FrequentlyAskedQuestion):
    class Meta:
        proxy = True
        verbose_name = _('Pregunta Frecuente (legacy)')
        verbose_name_plural = _('Preguntas Frecuentes (legacy)')

__all__ = [
    'Section', 'Banner', 'BannerMultimedia', 'BannerMultimediaMobile', 'BannerSection', 'SeoText',
    'Suggestion', 'CoursesInUserFolder', 'CategoryDetail', 'VideosDetailCategory', 'CountriesImages',
    'CountriesImagesSection','StudyWork', 'StudyWorkCountry',  'OfficeTelephones',
    'WhoWeAre', 'Testimonials', 'SocialResponsibility', 'QuienesSomos', 'Testimonios', 'ResponsabilidadSocial',
    'Gratitude','FrequentlyAskedQuestion','Agradecimientos','PreguntasFrecuentes'
    ]