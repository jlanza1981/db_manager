from django.db import models
from django.utils.translation import gettext_lazy as _
from social_core.utils import slugify

from core.models import SoftDeletionModel, BaseModel
from media.models import Multimedia
from share.choices.choices import TYPE_BANNER, TYPE_CATEGORY, GENDER_CHOICES
from share.path_and_rename import path_and_rename


def testimonial_upload_to(instance, filename):
    return path_and_rename('testimonios', filename)

def advisor_upload_to(instance, filename):
    return path_and_rename('asesores', filename)

class Section(BaseModel):
    nombre = models.CharField(max_length=100, null=False, blank=False, verbose_name=_('Nombre de Sección'))

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'secciones'
        verbose_name = _('Sección')
        verbose_name_plural = _('Secciones')

class Banner(BaseModel):
    def rename_archivo(self, filename):
        return path_and_rename("banners", filename)

    multimedia = models.ManyToManyField('media.Multimedia', through='BannerMultimedia', related_name='banner_multimedia')
    multimedia_movil = models.ManyToManyField('media.Multimedia', through='BannerMultimediaMobile', related_name='banner_multimedia_movil')
    tipo = models.CharField(max_length=1, default='P', choices=TYPE_BANNER, verbose_name=_('Tipo de Banner'))
    fecha_inicio = models.DateField(null=True, blank=True, verbose_name=_('Fecha de Inicio'))
    fecha_final = models.DateField(null=True, blank=True, verbose_name=_('Fecha Final'))

    def __str__(self):
        return getattr(self, 'titulo', f"Banner {self.pk}")

    class Meta:
        db_table = 'banners'
        verbose_name = _('Banner')
        verbose_name_plural = _('Banners')

class BannerMultimedia(SoftDeletionModel):
    banner = models.ForeignKey(Banner, on_delete=models.PROTECT, verbose_name=_('Banner'), related_name='banner_banner')
    multimedia = models.ForeignKey('media.Multimedia', on_delete=models.PROTECT, verbose_name=_('Multimedia'), related_name='multimedia_banner')
    posicion = models.PositiveIntegerField(null=False, blank=False, default=1, verbose_name=_('Posición'))
    titulo = models.CharField(max_length=500, null=True, blank=True, verbose_name=_('Titulo'))
    subtitulo = models.CharField(max_length=500, null=True, blank=True, verbose_name=_('Subtitulo'))
    url_video = models.URLField(max_length=300, null=True, blank=True, default="", verbose_name=_('URL del video de youtube'))
    url_enlace = models.URLField(max_length=500, null=True, blank=True, default="", verbose_name=_('URL Pagina'))

    class Meta:
        db_table = 'banners_multimedia'
        verbose_name = _('Multimedia de Banners')
        verbose_name_plural = _('Multimedia de Banners')

class BannerMultimediaMobile(SoftDeletionModel):
    banner = models.ForeignKey('Banner', related_name='banner_movil', on_delete=models.PROTECT)
    multimedia = models.ForeignKey('media.Multimedia', related_name='multimedia_movil', on_delete=models.PROTECT)
    posicion = models.PositiveIntegerField(null=False, blank=False, default=1, verbose_name=_('Posición'))
    titulo = models.CharField(max_length=500, null=True, blank=True, verbose_name=_('Titulo'))
    url_enlace = models.URLField(max_length=500, null=True, blank=True, default="", verbose_name=_('URL Pagina'))

    class Meta:
        db_table = 'banners_multimedia_movil'
        verbose_name = _('Banners Multimedia Movil')
        verbose_name_plural = _('Banners Multimedia Movil')

class BannerSection(BaseModel):
    TIPO = (('P', _('Principal')), ('S', _('Promocional')))
    banners = models.ForeignKey(Banner, on_delete=models.PROTECT, related_name='banner_section_banners', verbose_name=_('Banners'))
    pais_seccion = models.ForeignKey('geography.Countries', verbose_name=_('País'), on_delete=models.PROTECT, related_name='banner_section_country')
    seccion = models.ForeignKey(Section,  verbose_name=_('Sección de la Pagina'), on_delete=models.PROTECT, related_name='banner_section_section')
    tipo = models.CharField(max_length=1, null=False, blank=True, default='P', choices=TIPO, verbose_name=_('Tipo de Banner'))

    class Meta:
        db_table = 'banners_pais_seccion'
        verbose_name = _('Banners por Pais y Sección')
        verbose_name_plural = _('Banners por Paises y Secciones')
        unique_together = (('pais_seccion', 'seccion'), )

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
    pais = models.ManyToManyField('geography.Countries', verbose_name=_('Paises'))
    seccion = models.ManyToManyField(Section, verbose_name=_('Secciones de la Página'))

    def __str__(self):
        return str(self.titulo)

    class Meta:
        db_table = 'seo_textos'
        verbose_name = _('Texto SEO por Pais y Sección')
        verbose_name_plural = _('Textos SEO por Paises y Secciones')

class Suggestion(BaseModel):
    nombre = models.CharField(max_length=100, verbose_name=_('Nombre'))
    apellido = models.CharField(max_length=100, verbose_name=_('Apellido'))
    telefono = models.CharField(max_length=20, verbose_name=_('Numero de Teléfono'))
    email = models.EmailField(max_length=80, db_index=True, verbose_name=_('Correo Electronico'))
    direccion = models.TextField(verbose_name=_('Dirección'))
    pais = models.ForeignKey('geography.Countries', on_delete=models.PROTECT, verbose_name=_('País'), related_name='Suggestion_country')
    ciudad = models.ForeignKey('geography.Cities', on_delete=models.PROTECT, verbose_name=_('Ciudad'), related_name='Suggestion_city')
    descripcion = models.TextField(verbose_name=_('Descripción'))
    respondido = models.BooleanField(blank=True, default=False, verbose_name=_('Respondido'))

    def __str__(self):
        return self.descripcion

    class Meta:
        db_table = 'sugerencias'
        verbose_name = _('Sugerencia')
        verbose_name_plural = _('Sugerencias')

class CoursesInUserFolder(BaseModel):
    usuario = models.ForeignKey('core.User', on_delete=models.PROTECT, verbose_name=_('Usuario'), related_name='course_in_user_folder_user')
    curso = models.ForeignKey('courses.CampusCourse', on_delete=models.PROTECT, null=True, blank=True, default=None, verbose_name=_('Curso'), related_name='course_in_user_folder_course')
    intensidad = models.ForeignKey('courses.Intensity', on_delete=models.PROTECT, null=True, blank=True, default=None, verbose_name=_('Intensidad'), related_name='course_in_user_folder_intensity')
    programa = models.ForeignKey('courses.CampusPrograms', on_delete=models.PROTECT, null=True, blank=True, default=None, verbose_name=_('Programa'), related_name='course_in_user_folder_program')

    class Meta:
        db_table = 'carpeta_cursos_usuarios'
        verbose_name = _('Curso en la carpeta del usuario')
        verbose_name_plural = _('Cursos en la carpeta del usuario')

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
    detalle = models.ForeignKey('CategoryDetail', on_delete=models.PROTECT, verbose_name=_('Detalle de Categoria'), related_name='requirements_detail_category_detail_category')
    titulo = models.CharField(max_length=200, null=False, blank=False, verbose_name=_('Titulo'))
    descripcion = models.TextField(null=False, blank=False, verbose_name=_('Descripción'))
    imagen = models.ForeignKey('media.Multimedia', null=True, on_delete=models.PROTECT)

    class Meta:
        db_table = 'detalle_categorias_requisitos'
        verbose_name = _('Requisito de Detalle de Categoria')
        verbose_name_plural = _('Requisitos de Detalles de Categorias')

class VideosDetailCategory(BaseModel):
    detalle = models.ForeignKey('CategoryDetail', on_delete=models.PROTECT, verbose_name=_('Detalle de Categoria'), related_name='videos_detail_category_detail_category')
    url_video = models.URLField(max_length=300, null=True, blank=True, default="", verbose_name=_('URL del video'))

    class Meta:
        db_table = 'detalle_categorias_videos'
        verbose_name = _('Requisito de Detalle de Categoria')
        verbose_name_plural = _('Requisitos de Detalles de Categorias')

class CountriesImagesSection(models.Model):
    pais_imagen = models.ForeignKey('core.CountriesImages', on_delete=models.PROTECT, verbose_name=_('Imagen de Pais'), related_name='countries_images_section_country')
    seccion = models.ForeignKey('Section',on_delete=models.PROTECT, verbose_name=_('Sección de la Pagina'), related_name='countries_images_section_section')

    class Meta:
        db_table = 'paises_imagen_seccion'
        verbose_name = _('Imagen de Paises por Seccion')
        verbose_name_plural = _('Imagenes de Paises por Secciones')

class StudyWork(BaseModel):
    pais = models.ManyToManyField('geography.Countries')
    titulo = models.CharField(max_length=200, null=False, blank=False, verbose_name=_('Titulo'))
    descripcion = models.TextField(null=False, blank=False, verbose_name=_('Descripción'))
    multimedia = models.ManyToManyField('media.Multimedia')
    default = models.BooleanField(default=False, verbose_name=_('Speech de venta por defecto?'))


    def __str__(self):
        return self.titulo

    class Meta:
        db_table = 'estudia_trabaja'
        verbose_name = _('Estudia Trabaja')
        verbose_name_plural = _('Estudia Trabaja')

class StudyWorkCountry(SoftDeletionModel):
    url = models.SlugField(max_length=255, null=False, blank=False)
    imagen = models.ForeignKey('media.Multimedia', on_delete=models.PROTECT, verbose_name=_('Imagen'), related_name='study_work_country_image')
    descripcion_pais = models.TextField(null=False, blank=False, verbose_name=_('Descripción'))
    pais = models.ForeignKey('geography.Countries', on_delete=models.PROTECT, verbose_name=_('Pais'), related_name='study_work_country_country')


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
        verbose_name = _('Quienes Somos')
        verbose_name_plural = _('Quienes Somos')

class Testimonials(SoftDeletionModel):
    pais = models.ForeignKey('geography.Countries', default='CAN', on_delete=models.PROTECT, verbose_name=_('Pais de Residencia'), related_name='testimonials_country')
    secciones = models.ForeignKey('Section', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Secciones de la Pagina'), related_name='testimonials_section')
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
        verbose_name = _('Testimonio')
        verbose_name_plural = _('Testimonios')

class SocialResponsibility(BaseModel):
    pais = models.ManyToManyField('geography.Countries')
    titulo = models.CharField(max_length=100, verbose_name=_('Titulo'))
    multimedia = models.ManyToManyField('media.Multimedia')
    descripcion = models.TextField(verbose_name=_('Descripción'))

    def __str__(self):
        return self.titulo

    class Meta:
        db_table = 'responsabilidad_social'
        verbose_name = _('Responsabilidad Social')
        verbose_name_plural = _('Responsabilidades Sociales')

class Gratitude(BaseModel):
    pais = models.ManyToManyField('geography.Countries')
    titulo = models.CharField(max_length=100, verbose_name=_('Titulo'))
    descripcion = models.TextField(verbose_name=_('Descripción'))
    multimedia = models.ManyToManyField('media.Multimedia')

    def __str__(self):
        return self.titulo

    class Meta:
        db_table = 'agradecimientos'
        verbose_name = _('Agradecimiento')
        verbose_name_plural = _('Agradecimientos')

class FrequentlyAskedQuestion(BaseModel):
    secciones = models.ForeignKey('Section', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Sección de la Pagina'), related_name='faq_section')
    pregunta = models.CharField(max_length=100, unique=True, verbose_name=_('Pregunta'))
    respuesta = models.TextField(null=True, blank=True, verbose_name=_('Respuesta'))
    multimedia = models.ManyToManyField('media.Multimedia')

    def __str__(self):
        return self.pregunta

    class Meta:
        db_table = 'preguntas_frecuentes'
        verbose_name = _('Pregunta Frecuente')
        verbose_name_plural = _('Preguntas Frecuentes')

class Advisor(BaseModel):
    #ESTE MODELO ES DE LA SECCION PORQUE LC DE LA PAGINA WEB
    nombre = models.CharField(max_length=200, null=False, blank=False, verbose_name=_('Nombre'))
    apellido = models.CharField(max_length=200, null=False, blank=False, verbose_name=_('Apellido'))
    cedula = models.CharField(max_length=15, null=False, blank=False, db_index=True, unique=True,         verbose_name=_('Documento de Identidad'))
    edad = models.PositiveIntegerField(null=False, blank=False, default=0, verbose_name=_('Edad'))
    descripcion = models.TextField(null=False, blank=False, verbose_name=_('Descripción'))
    genero = models.CharField(choices=GENDER_CHOICES, max_length=15, null=False, blank=False, verbose_name=_('Genero'))
    telefono = models.CharField(max_length=20, null=False, blank=False, verbose_name=_('Teléfono'))
    correo = models.EmailField(max_length=80, null=False, blank=False, db_index=True, unique=True, verbose_name=_('Correo Electronico'))
    foto = models.FileField(max_length=200, null=False, blank=False, upload_to=advisor_upload_to, verbose_name=_('Foto'))
    fecha_nacimiento = models.DateField(auto_now_add=False, editable=True, null=False, blank=False, verbose_name=_('Fecha de Nacimiento'))
    activo = models.BooleanField(default=True, verbose_name=_('Activo'))
    pais = models.ForeignKey('geography.Countries', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Pais de Asesoria'))

    def __str__(self):
        return self.nombre + " " + self.apellido

    class Meta:
        db_table = 'asesores'
        verbose_name = _('Asesor')
        verbose_name_plural = _('Asesores')