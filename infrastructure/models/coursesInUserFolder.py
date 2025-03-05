from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.coursesHeadquarters import CursosSedes
from infrastructure.models.headquartersPrograms import ProgramasSedes
from infrastructure.models.intensity import Intensidad
from infrastructure.models.users import Usuarios


class CarpetaCursosUsuario(Modelo):
	usuario = models.ForeignKey(Usuarios, on_delete=models.CASCADE)
	curso = models.ForeignKey(CursosSedes, on_delete=models.CASCADE, null=True, blank=True)
	intensidad = models.ForeignKey(Intensidad, on_delete=models.CASCADE, null=True, blank=True, default=None)
	programa = models.ForeignKey(ProgramasSedes, on_delete=models.CASCADE, null=True, blank=True, default=None)

	class Meta:
		db_table = 'carpeta_cursos_usuarios'
		verbose_name = _('Curso en la carpeta del usuario')
		verbose_name_plural = _('Cursos en la carpeta del usuario')