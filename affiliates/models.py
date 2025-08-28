from django.db import models
from django.utils.translation import gettext_lazy as _

# ============ Canonical English Models (managed=False) ============
# NOTE: All models map existing legacy tables; managed=False avoids schema changes now.

class Affiliate(models.Model):
    ESTATUS = (
        ('P', _('Postulado')),
        ('A', _('Aprobado')),
        ('R', _('Rechazado')),
    )
    usuario = models.OneToOneField('core.Usuarios', null=True, blank=True, on_delete=models.CASCADE, related_name='afiliado')
    codigo = models.CharField(max_length=100, default='', unique=True, verbose_name=_('Código del Afiliado'))
    traficos = models.ManyToManyField('affiliates.TrafficMonetization', blank=True)
    respuestas = models.ManyToManyField('affiliates.AffiliateOption', blank=True)
    activo = models.BooleanField(default=True)
    plataforma = models.BooleanField(default=False, verbose_name=_('Tiene Plataforma web'))
    organizacion = models.CharField(max_length=150, default='', null=True, blank=False, verbose_name=_('¿Organización que representa?'))
    descripcion_plataforma = models.CharField(max_length=200, default='', null=True, blank=False, verbose_name=_('¿De que trata la plataforma?'))
    estatus = models.CharField(max_length=1, choices=ESTATUS, default='P', verbose_name=_('Estatus'))
    class Meta:
        db_table = 'afldo_usuarios_afiliados'
        managed = False
        ordering = ('usuario',)
        verbose_name = _('Affiliate')
        verbose_name_plural = _('Affiliates')
    def __str__(self):
        return f"{self.codigo}"

class AffiliateReferral(models.Model):
    usuario = models.ForeignKey('core.Usuarios', on_delete=models.PROTECT)
    afiliado = models.ForeignKey('affiliates.Affiliate', null=True, blank=True, on_delete=models.PROTECT)
    asesor = models.ForeignKey('infrastructure.UsuariosAsesores', null=True, blank=True, on_delete=models.CASCADE)
    class Meta:
        db_table = 'afldo_referidos_afiliados'
        managed = False
        unique_together = (('usuario', 'afiliado'),)
        verbose_name = _('Affiliate Referral')
        verbose_name_plural = _('Affiliate Referrals')

class AffiliatePermission(models.Model):
    name = models.CharField(_('name'), max_length=255)
    content_type = models.ForeignKey('contenttypes.ContentType', models.CASCADE, verbose_name=_('content type'), related_name='afiliado_content_type')
    codename = models.CharField(_('codename'), max_length=100)
    class Meta:
        db_table = 'afldo_auth_permission'
        managed = False
        unique_together = (('content_type', 'codename'),)
        ordering = ('content_type__app_label', 'content_type__model','codename')
        verbose_name = _('Affiliate permission')
        verbose_name_plural = _('Affiliate permissions')
    def __str__(self):
        return f"{self.content_type}:{self.codename}"

class AffiliateGroup(models.Model):
    name = models.CharField(_('name'), max_length=80, unique=True)
    permissions = models.ManyToManyField('affiliates.AffiliatePermission', blank=True, related_name='affiliate_permissions', verbose_name=_('permissions'))
    class Meta:
        db_table = 'afldo_auth_group'
        managed = False
        verbose_name = _('Affiliate group')
        verbose_name_plural = _('Affiliate groups')
    def __str__(self):
        return self.name

class AffiliateQuestion(models.Model):
    descripcion = models.CharField(max_length=200, default='', verbose_name=_('Pregunta'))
    class Meta:
        db_table = 'afldo_preguntas'
        managed = False
        verbose_name = _('Affiliate Question')
        verbose_name_plural = _('Affiliate Questions')
    def __str__(self):
        return self.descripcion

class AffiliateOption(models.Model):
    pregunta = models.ForeignKey('affiliates.AffiliateQuestion', related_name='opciones', on_delete=models.CASCADE)
    descripcion = models.CharField(max_length=200, default='', verbose_name=_('Opción de pregunta'))
    class Meta:
        db_table = 'afldo_opciones'
        managed = False
        verbose_name = _('Affiliate Option')
        verbose_name_plural = _('Affiliate Options')
    def __str__(self):
        return f"{self.pregunta_id}:{self.descripcion}"

class TrafficMonetization(models.Model):
    descripcion = models.CharField(max_length=150)
    class Meta:
        db_table = 'afldo_trafico_monetizacion'
        managed = False
        verbose_name = _('Affiliate Traffic Monetization')
        verbose_name_plural = _('Affiliate Traffic Monetization')
    def __str__(self):
        return self.descripcion

class AffiliateTraffic(models.Model):
    afiliado = models.ForeignKey('affiliates.Affiliate', on_delete=models.PROTECT)
    trafico = models.ForeignKey('affiliates.TrafficMonetization', on_delete=models.PROTECT)
    class Meta:
        db_table = 'afldo_trafico_afiliados'
        managed = False
        unique_together = ('afiliado','trafico')
        verbose_name = _('Affiliate Traffic Link')
        verbose_name_plural = _('Affiliate Traffic Links')

class AffiliateMedia(models.Model):
    archivo = models.CharField(max_length=50, verbose_name=_('Archivo'))
    nombre_archivo = models.CharField(max_length=150)
    sm = models.CharField(max_length=50)
    md = models.CharField(max_length=50)
    lg = models.CharField(max_length=50)
    tipo_archivo = models.CharField(max_length=1)
    titulo = models.CharField(max_length=150)
    texto_alternativo = models.CharField(max_length=150)
    path = models.CharField(max_length=100, verbose_name=_('Nombre directorio'))
    created_at = models.DateTimeField(auto_now_add=True, editable=False)
    updated_at = models.DateTimeField(auto_now=True, editable=False)
    class Meta:
        db_table = 'afldo_multimedia'
        managed = False
        verbose_name = _('Affiliate Media')
        verbose_name_plural = _('Affiliate Media Items')
    def __str__(self):
        return self.nombre_archivo

class AffiliateBanner(models.Model):
    multimedia = models.ManyToManyField('affiliates.AffiliateMedia', through='affiliates.AffiliateBannerMedia')
    multimedia_movil = models.ManyToManyField('affiliates.AffiliateMedia', through='affiliates.AffiliateBannerMediaMobile', related_name='movil')
    created_at = models.DateTimeField(auto_now_add=True, editable=False)
    updated_at = models.DateTimeField(auto_now=True, editable=False)
    class Meta:
        db_table = 'afldo_banners'
        managed = False
        verbose_name = _('Affiliate Banner')
        verbose_name_plural = _('Affiliate Banners')

class AffiliateBannerMedia(models.Model):
    banner = models.ForeignKey('affiliates.AffiliateBanner', related_name='banners_multimedia_affiliate', on_delete=models.CASCADE)
    multimedia = models.ForeignKey('affiliates.AffiliateMedia', related_name='multimedia_affiliate', on_delete=models.CASCADE)
    posicion = models.PositiveIntegerField(default=1, verbose_name=_('Posición'))
    titulo = models.CharField(max_length=200, null=True, blank=True, verbose_name=_('Titulo'))
    subtitulo = models.CharField(max_length=200, null=True, blank=True, verbose_name=_('Subtitulo'))
    url_video = models.URLField(max_length=300, null=True, blank=True, default="", verbose_name=_('URL del video de youtube'))
    url_enlace = models.URLField(max_length=300, null=True, blank=True, default="", verbose_name=_('URL Pagina'))
    activo = models.BooleanField(default=True, verbose_name=_('Activo'))
    created_at = models.DateTimeField(auto_now_add=True, editable=False)
    updated_at = models.DateTimeField(auto_now=True, editable=False)
    class Meta:
        db_table = 'afldo_banners_multimedia'
        managed = False
        verbose_name = _('Affiliate Banner Media')
        verbose_name_plural = _('Affiliate Banner Media Items')

class AffiliateBannerMediaMobile(models.Model):
    banner = models.ForeignKey('affiliates.AffiliateBanner', related_name='banners_multimedia_movil_affiliate', on_delete=models.CASCADE)
    multimedia = models.ForeignKey('affiliates.AffiliateMedia', related_name='multimedia_movil_affiliate', on_delete=models.CASCADE)
    posicion = models.PositiveIntegerField(default=1, verbose_name=_('Posición'))
    titulo = models.CharField(max_length=200, null=True, blank=True, verbose_name=_('Titulo'))
    activo = models.BooleanField(default=True, verbose_name=_('Activo'))
    url_enlace = models.URLField(max_length=300, null=True, blank=True, default="", verbose_name=_('URL Pagina'))
    created_at = models.DateTimeField(auto_now_add=True, editable=False)
    updated_at = models.DateTimeField(auto_now=True, editable=False)
    class Meta:
        db_table = 'afldo_banners_multimedia_movil'
        managed = False
        verbose_name = _('Affiliate Banner Media Mobile')
        verbose_name_plural = _('Affiliate Banner Media Mobile Items')

class AffiliateBannerSection(models.Model):
    banners = models.ForeignKey('affiliates.AffiliateBanner', related_name='banners', on_delete=models.CASCADE)
    pais = models.ForeignKey('geography.Country', null=True, related_name='banners_secciones', on_delete=models.CASCADE, verbose_name=_('País'))
    seccion = models.ForeignKey('affiliates.AffiliateWebSection', related_name='banners_secciones', on_delete=models.CASCADE, verbose_name=_('Sección de la Pagina'))
    class Meta:
        db_table = 'afldo_banners_pais_seccion'
        managed = False
        unique_together = (('pais', 'seccion'),)
        verbose_name = _('Affiliate Banner Section')
        verbose_name_plural = _('Affiliate Banner Sections')

class AffiliateWebSection(models.Model):
    nombre = models.CharField(max_length=100, verbose_name=_('Nombre de Sección'))
    created_at = models.DateTimeField(auto_now_add=True, editable=False)
    updated_at = models.DateTimeField(auto_now=True, editable=False)
    class Meta:
        db_table = 'afldo_secciones'
        managed = False
        verbose_name = _('Affiliate Web Section')
        verbose_name_plural = _('Affiliate Web Sections')
    def __str__(self):
        return self.nombre

class AffiliatePageApp(models.Model):
    TIPOS_CHOICES = ((('P'), _('Página Web')),(('A'), _('App')))
    afiliado = models.ForeignKey('affiliates.Affiliate', related_name='paginas_apps', on_delete=models.CASCADE)
    url = models.CharField(max_length=150)
    tipo = models.CharField(max_length=2, choices=TIPOS_CHOICES)
    class Meta:
        db_table = 'afldo_paginas_y_apps'
        managed = False
        verbose_name = _('Affiliate Page/App')
        verbose_name_plural = _('Affiliate Pages/Apps')
    def __str__(self):
        return f"{self.afiliado_id}:{self.url}"

class AffiliateCourseLink(models.Model):
    afiliado = models.ForeignKey('affiliates.Affiliate', on_delete=models.CASCADE)
    institucion = models.ForeignKey('institutions.Institution', null=True, on_delete=models.CASCADE)
    pais = models.ForeignKey('geography.Country', null=True, on_delete=models.CASCADE)
    categoria = models.ForeignKey('catalog.Category', null=True, on_delete=models.CASCADE)
    cursos = models.ManyToManyField('courses.CampusCourse')
    programas = models.ManyToManyField('courses.CampusPrograms')
    ciudad = models.ForeignKey('geography.City', null=True, on_delete=models.CASCADE)
    class Meta:
        db_table = 'afldo_usuarios_afiliados_cursos'
        managed = False
        ordering = ('afiliado',)
        verbose_name = _('Affiliate Course Link')
        verbose_name_plural = _('Affiliate Course Links')

# ============ Legacy Spanish Proxies (compat) ============
class Afiliados(Affiliate):
    class Meta:
        proxy = True
        verbose_name = _('Afiliado (legacy)')
        verbose_name_plural = _('Afiliados (legacy)')
class ReferidosAfiliados(AffiliateReferral):
    class Meta:
        proxy = True
        verbose_name = _('Referido Afiliado (legacy)')
        verbose_name_plural = _('Referidos Afiliados (legacy)')
class Permission(AffiliatePermission):
    class Meta:
        proxy = True
        verbose_name = _('Permiso Afiliado (legacy)')
        verbose_name_plural = _('Permisos Afiliado (legacy)')
class Group(AffiliateGroup):
    class Meta:
        proxy = True
        verbose_name = _('Grupo Afiliado (legacy)')
        verbose_name_plural = _('Grupos Afiliado (legacy)')
class Preguntas(AffiliateQuestion):
    class Meta:
        proxy = True
        verbose_name = _('Pregunta (legacy)')
        verbose_name_plural = _('Preguntas (legacy)')
class Opciones(AffiliateOption):
    class Meta:
        proxy = True
        verbose_name = _('Opción (legacy)')
        verbose_name_plural = _('Opciones (legacy)')
class TraficosMonetizacion(TrafficMonetization):
    class Meta:
        proxy = True
        verbose_name = _('Tráfico Monetización (legacy)')
        verbose_name_plural = _('Tráficos Monetización (legacy)')
class TraficoAfiliados(AffiliateTraffic):
    class Meta:
        proxy = True
        verbose_name = _('Tráfico Afiliado (legacy)')
        verbose_name_plural = _('Tráficos Afiliado (legacy)')
class MultimediaAffiliate(AffiliateMedia):
    class Meta:
        proxy = True
        verbose_name = _('Multimedia Afiliado (legacy)')
        verbose_name_plural = _('Multimedias Afiliado (legacy)')
class BannersAffiliate(AffiliateBanner):
    class Meta:
        proxy = True
        verbose_name = _('Banner Afiliado (legacy)')
        verbose_name_plural = _('Banners Afiliado (legacy)')
class BannersMultimediaAffiliate(AffiliateBannerMedia):
    class Meta:
        proxy = True
        verbose_name = _('Banner Multimedia Afiliado (legacy)')
        verbose_name_plural = _('Banners Multimedia Afiliado (legacy)')
class BannersMultimediaMovilAffiliate(AffiliateBannerMediaMobile):
    class Meta:
        proxy = True
        verbose_name = _('Banner Multimedia Móvil Afiliado (legacy)')
        verbose_name_plural = _('Banners Multimedia Móvil Afiliado (legacy)')
class BannersSeccionesAffiliate(AffiliateBannerSection):
    class Meta:
        proxy = True
        verbose_name = _('Banner Sección Afiliado (legacy)')
        verbose_name_plural = _('Banners Sección Afiliado (legacy)')
class AffiliatesWebSection(AffiliateWebSection):
    class Meta:
        proxy = True
        verbose_name = _('Sección Afiliado (legacy)')
        verbose_name_plural = _('Secciones Afiliado (legacy)')
class PaginasApps(AffiliatePageApp):
    class Meta:
        proxy = True
        verbose_name = _('Página/App Afiliado (legacy)')
        verbose_name_plural = _('Páginas/Apps Afiliado (legacy)')
class AfiliadosCursos(AffiliateCourseLink):
    class Meta:
        proxy = True
        verbose_name = _('Cursos Afiliado (legacy)')
        verbose_name_plural = _('Cursos Afiliado (legacy)')

