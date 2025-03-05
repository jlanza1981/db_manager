from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.coursesHeadquarters import CursosSedes
from infrastructure.models.headquartersPrograms import ProgramasSedes
from infrastructure.models.intensity import Intensidad
from infrastructure.models.users import Usuarios


class FavoritoCurso(Modelo):
	usuario = models.ForeignKey(Usuarios, on_delete=models.CASCADE)
	curso_sede = models.ForeignKey(
		CursosSedes, on_delete=models.CASCADE, null=True, blank=True)
	programa_sede = models.ForeignKey(
		ProgramasSedes,
		on_delete=models.CASCADE,
		null=True,
		blank=True,
		default=None)
	intensidad = models.ForeignKey(Intensidad, on_delete=models.CASCADE, null=True, blank=True, default=None)


	class Meta:
		db_table = 'favorito_curso'
		verbose_name = _('Favorito de Curso')
		verbose_name_plural = _('Favoritos de Cursos')