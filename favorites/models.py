from django.db import models
from django.utils.translation import gettext_lazy as _
from core.models import BaseModel

class FavoriteAccommodation(BaseModel):
    usuario = models.ForeignKey('core.User', on_delete=models.PROTECT)
    inmueble = models.ForeignKey('housing.Property', on_delete=models.PROTECT)
    
    class Meta:
        db_table = 'favorito_alojamiento'
        verbose_name = _('Favorito Alojamiento')
        verbose_name_plural = _('Favoritos Alojamiento')

class FavoriteCourse(BaseModel):
    usuario = models.ForeignKey('core.User', on_delete=models.PROTECT)
    curso_sede = models.ForeignKey('courses.CampusCourse', on_delete=models.PROTECT, null=True, blank=True)
    programa_sede = models.ForeignKey('courses.CampusPrograms', on_delete=models.PROTECT, null=True, blank=True, default=None)
    intensidad = models.ForeignKey('courses.Intensity', on_delete=models.PROTECT, null=True, blank=True, default=None)
    
    class Meta:
        db_table = 'favorito_curso'
        verbose_name = _('Favorito Curso')
        verbose_name_plural = _('Favoritos Curso')

class FavoriteEvent(BaseModel):
    usuario = models.ForeignKey('core.User', on_delete=models.PROTECT)
    evento = models.ForeignKey('events.CompanyEvent', on_delete=models.PROTECT)

    class Meta:
        db_table = 'favorito_evento'
        verbose_name = _('Favorito Evento')
        verbose_name_plural = _('Favoritos Evento')

class FavoriteInstitution(BaseModel):
    user = models.ForeignKey('core.User', on_delete=models.PROTECT)
    campus = models.ForeignKey('institutions.Campus', on_delete=models.PROTECT)

    class Meta:
        db_table = 'favorito_institucion'
        verbose_name = _('Favorito Institución')
        verbose_name_plural = _('Favoritos Institución')

class FavoriteNews(BaseModel):
    user = models.ForeignKey('core.User', on_delete=models.PROTECT)
    post = models.ForeignKey('blog.BlogPosts', on_delete=models.PROTECT)

    class Meta:
        db_table = 'favorito_noticia'
        verbose_name = _('Favorito Noticia')
        verbose_name_plural = _('Favoritos Noticia')

class FavoriteIntegrationPlan(BaseModel):
    usuario = models.ForeignKey('core.User', on_delete=models.PROTECT)
    plan_integracion = models.ForeignKey('services.IntegrationServicePlan', on_delete=models.PROTECT)

    class Meta:
        db_table = 'favorito_plan_integracion'
        verbose_name = _('Favorito Plan Integración')
        verbose_name_plural = _('Favoritos Plan Integración')

class FavoriteInsuranceProvider(BaseModel):
    usuario = models.ForeignKey('core.User', on_delete=models.PROTECT)
    proveedor = models.ForeignKey('services.InsuranceProvider', on_delete=models.PROTECT)

    class Meta:
        db_table = 'favorito_proveedor_seguros'
        verbose_name = _('Favorito Proveedor Seguro')
        verbose_name_plural = _('Favoritos Proveedor Seguro')

class FavoriteStudyWork(BaseModel):
    usuario = models.ForeignKey('core.User', on_delete=models.PROTECT)
    estudia_trabaja = models.ForeignKey('website.StudyWorkCountry', on_delete=models.PROTECT)

    class Meta:
        db_table = 'favorito_estudia_trabaja'
        verbose_name = _('Favorito Estudia y Trabaja')
        verbose_name_plural = _('Favoritos Estudia y Trabaja')

class Favorite(BaseModel):
    id_usuario = models.ForeignKey('core.User', on_delete=models.PROTECT, db_column='id_usuario')
    secciones = models.ForeignKey('website.Section', null=True, blank=True, on_delete=models.PROTECT, verbose_name=_('Secciones de la Pagina'))

    def __str__(self):
        return self.secciones

    class Meta:
        db_table = 'favoritos'
        verbose_name = _('Favorito')
        verbose_name_plural = _('Favoritos')

# Favoritos de evento expomundo
class FavoriteWorldExpoEvent(BaseModel):
    usuario = models.ForeignKey('core.User', on_delete=models.PROTECT)
    evento = models.ForeignKey('company_world_exhibitions.WorldExpoEvent', on_delete=models.PROTECT)

    class Meta:
        db_table = 'favorito_evento_expomundo'
        verbose_name = _('Favorito evento expomundo')
        verbose_name_plural = _('Favoritos eventos expomundo')



