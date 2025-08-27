from django.db import models
from django.utils.translation import gettext_lazy as _
from core.models import BaseModel

# ==== Favoritos (Modelos Centrales) ====
class FavoriteAccommodation(BaseModel):
    user = models.ForeignKey('core.User', on_delete=models.CASCADE)
    accommodation = models.ForeignKey('infrastructure.models.immovables.Inmuebles', on_delete=models.CASCADE)
    class Meta:
        db_table = 'favorito_alojamiento'
        managed = False
        verbose_name = _('Favorito Alojamiento')
        verbose_name_plural = _('Favoritos Alojamiento')

class FavoriteCourse(BaseModel):
    user = models.ForeignKey('core.User', on_delete=models.CASCADE)
    course_campus = models.ForeignKey('infrastructure.models.coursesHeadquarters.CursosSedes', on_delete=models.CASCADE, null=True, blank=True)
    program_campus = models.ForeignKey('infrastructure.models.headquartersPrograms.ProgramasSedes', on_delete=models.CASCADE, null=True, blank=True, default=None)
    intensity = models.ForeignKey('infrastructure.models.intensity.Intensidad', on_delete=models.CASCADE, null=True, blank=True, default=None)
    class Meta:
        db_table = 'favorito_curso'
        managed = False
        verbose_name = _('Favorito Curso')
        verbose_name_plural = _('Favoritos Curso')

class FavoriteEvent(BaseModel):
    user = models.ForeignKey('core.User', on_delete=models.CASCADE)
    event = models.ForeignKey('infrastructure.models.recreationalEvents.Evento', on_delete=models.CASCADE)
    class Meta:
        db_table = 'favorito_evento'
        managed = False
        verbose_name = _('Favorito Evento')
        verbose_name_plural = _('Favoritos Evento')

class FavoriteInstitution(BaseModel):
    user = models.ForeignKey('core.User', on_delete=models.CASCADE)
    campus = models.ForeignKey('institutions.Campus', on_delete=models.CASCADE)
    class Meta:
        db_table = 'favorito_institucion'
        managed = False
        verbose_name = _('Favorito Institución')
        verbose_name_plural = _('Favoritos Institución')

class FavoriteNews(BaseModel):
    user = models.ForeignKey('core.User', on_delete=models.CASCADE)
    post = models.ForeignKey('infrastructure.models.blogPosts.BlogPost', on_delete=models.CASCADE)
    class Meta:
        db_table = 'favorito_noticia'
        managed = False
        verbose_name = _('Favorito Noticia')
        verbose_name_plural = _('Favoritos Noticia')

class FavoriteIntegrationPlan(BaseModel):
    user = models.ForeignKey('core.User', on_delete=models.CASCADE)
    plan = models.ForeignKey('infrastructure.models.integrationServicePlans.PlanServicioIntegracion', on_delete=models.CASCADE)
    class Meta:
        db_table = 'favorito_plan_integracion'
        managed = False
        verbose_name = _('Favorito Plan Integración')
        verbose_name_plural = _('Favoritos Plan Integración')

class FavoriteInsuranceProvider(BaseModel):
    user = models.ForeignKey('core.User', on_delete=models.CASCADE)
    provider = models.ForeignKey('infrastructure.models.insuranceProvider.ProveedorSeguros', on_delete=models.CASCADE)
    class Meta:
        db_table = 'favorito_proveedor_seguros'
        managed = False
        verbose_name = _('Favorito Proveedor Seguro')
        verbose_name_plural = _('Favoritos Proveedor Seguro')

class FavoriteStudyWork(BaseModel):
    user = models.ForeignKey('core.User', on_delete=models.CASCADE)
    study_work = models.ForeignKey('infrastructure.models.studyWorkCountry.EstudiaTrabajaPais', on_delete=models.CASCADE)
    class Meta:
        db_table = 'favorito_estudia_trabaja'
        managed = False
        verbose_name = _('Favorito Estudia y Trabaja')
        verbose_name_plural = _('Favoritos Estudia y Trabaja')

class Favorite(BaseModel):
    user = models.ForeignKey('core.User', on_delete=models.CASCADE, db_column='id_usuario')
    section = models.ForeignKey('infrastructure.models.sections.Secciones', null=True, blank=True, on_delete=models.CASCADE, verbose_name=_('Secciones de la Pagina'))
    class Meta:
        db_table = 'favoritos'
        managed = False
        verbose_name = _('Favorito')
        verbose_name_plural = _('Favoritos')

# ==== Proxies Legacy (nombres originales en español) ====
class FavoritoAlojamiento(FavoriteAccommodation):
    class Meta:
        proxy = True
        verbose_name = _('Favorito de Alojamiento (legacy)')
        verbose_name_plural = _('Favoritos de Alojamientos (legacy)')

class FavoritoCurso(FavoriteCourse):
    class Meta:
        proxy = True
        verbose_name = _('Favorito de Curso (legacy)')
        verbose_name_plural = _('Favoritos de Cursos (legacy)')

class FavoritoEvento(FavoriteEvent):
    class Meta:
        proxy = True
        verbose_name = _('Favorito de Evento (legacy)')
        verbose_name_plural = _('Favoritos de Eventos (legacy)')

class FavoritoInstitucion(FavoriteInstitution):
    class Meta:
        proxy = True
        verbose_name = _('Favorito de Institución (legacy)')
        verbose_name_plural = _('Favoritos de Instituciones (legacy)')

class FavoritoNoticias(FavoriteNews):
    class Meta:
        proxy = True
        verbose_name = _('Favorito de Noticia (legacy)')
        verbose_name_plural = _('Favoritos de Noticias (legacy)')

class FavoritoPlanesIntegracion(FavoriteIntegrationPlan):
    class Meta:
        proxy = True
        verbose_name = _('Favorito de Plan de Integración (legacy)')
        verbose_name_plural = _('Favoritos de Planes de Integración (legacy)')

class FavoritoProveedoresSeguros(FavoriteInsuranceProvider):
    class Meta:
        proxy = True
        verbose_name = _('Favorito de Proveedor de Seguro (legacy)')
        verbose_name_plural = _('Favoritos de Proveedor de Seguros (legacy)')

class FavoritoEstudiaTrabaja(FavoriteStudyWork):
    class Meta:
        proxy = True
        verbose_name = _('Favorito de Estudia y Trabaja (legacy)')
        verbose_name_plural = _('Favoritos de Estudia y Trabaja (legacy)')

class Favoritos(Favorite):
    class Meta:
        proxy = True
        verbose_name = _('Favorito (legacy)')
        verbose_name_plural = _('Favoritos (legacy)')

__all__ = [
    'FavoriteAccommodation','FavoriteCourse','FavoriteEvent','FavoriteInstitution','FavoriteNews','FavoriteIntegrationPlan',
    'FavoriteInsuranceProvider','FavoriteStudyWork','Favorite',
    'FavoritoAlojamiento','FavoritoCurso','FavoritoEvento','FavoritoInstitucion','FavoritoNoticias','FavoritoPlanesIntegracion',
    'FavoritoProveedoresSeguros','FavoritoEstudiaTrabaja','Favoritos'
]

