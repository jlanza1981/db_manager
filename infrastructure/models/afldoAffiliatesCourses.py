from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.afldoAffiliates import Afiliados as UsuariosAfiliados
from infrastructure.models.afldoBaseModel import Modelo
from infrastructure.models.categories import Categorias
from infrastructure.models.citys import Ciudades
from infrastructure.models.countries import Paises
from infrastructure.models.coursesHeadquarters import CursosSedes
from infrastructure.models.headquartersPrograms import ProgramasSedes
from infrastructure.models.institution import Institucion


class AfiliadosCursos(Modelo):
    afiliado = models.ForeignKey(UsuariosAfiliados, on_delete=models.CASCADE)
    institucion = models.ForeignKey(Institucion, null=True, on_delete=models.CASCADE)
    pais = models.ForeignKey(Paises, null=True, on_delete=models.CASCADE)
    categoria = models.ForeignKey(Categorias, null=True, on_delete=models.CASCADE)
    cursos = models.ManyToManyField(CursosSedes)
    programas = models.ManyToManyField(ProgramasSedes)
    ciudad = models.ForeignKey(Ciudades,  null=True, on_delete=models.CASCADE)

    class Meta:
        db_table = 'afldo_usuarios_afiliados_cursos'
        verbose_name = _('Afiliado Curso')
        verbose_name_plural = _('Cursos de Afiliados')
        ordering = ('afiliado',)