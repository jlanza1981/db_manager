from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.helpers.pathAndRename import path_and_rename
from infrastructure.models.baseModel import Modelo
from infrastructure.models.correlativeLetters import LetrasCorrelativos
from infrastructure.models.users import Usuarios


class PlanillaInscripcion(Modelo):
	def rename_foto(self, filename):
		return path_and_rename("planillas_lc", filename)

	usuario = models.ForeignKey(Usuarios, on_delete=models.CASCADE)
	cotizacion_curso = models.IntegerField(blank=False, null=False, verbose_name=_('Curso Pagado'))
	nombre_contacto = models.CharField(max_length=60, blank=True, null=True, verbose_name=_('Nombre del Contacto'))
	apellido_contacto = models.CharField(max_length=60, blank=True, null=True, verbose_name=_('Apellido del Contacto'))
	correo_contacto = models.EmailField(max_length=80,  null=True, blank=True, verbose_name=_('Correo Electronico del Contacto'))
	direccion_contacto = models.TextField(max_length=250, null=True, blank=True, verbose_name=_('Dirección del Contacto'))
	telefono_contacto = models.CharField(max_length=20, null=True, blank=True, verbose_name=_('Teléfono del Contacto'))
	condicion_medica = models.CharField(max_length=200, null=True, blank=True, verbose_name=_('Condicion Médica'))
	fecha_llegada = models.DateTimeField(auto_now_add=False, editable=True, blank=True, null=True, verbose_name=_('Fecha de Llegada'))
	archivo = models.FileField(max_length=200, null=True,blank=True, upload_to=rename_foto, verbose_name=_('PDF'))
	correlativo = models.ForeignKey(LetrasCorrelativos, null=True, default=2, related_name='correlativo_planilla', on_delete=models.CASCADE)
	pagada = models.BooleanField(default=False)

	class Meta:
		db_table = 'planilla_inscripcion'
		verbose_name = _('Formulario de inscripción')
		verbose_name_plural = _('Formularios de inscripción')