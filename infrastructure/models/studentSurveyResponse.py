from django.db import models
from django.utils.translation import gettext_lazy as _
from infrastructure.models.baseModel import Modelo
from infrastructure.models.survey import Survey
from infrastructure.models.users import Usuarios


class StudentSurveyResponse(Modelo):
		student = models.ForeignKey(Usuarios, on_delete=models.PROTECT, related_name='survey_responses', verbose_name=_('Estudiante'))
		survey = models.ForeignKey(Survey, on_delete=models.PROTECT, related_name='responses', verbose_name=_('Encuesta'))
		advisor = models.ForeignKey(Usuarios,  on_delete=models.SET_NULL, null=True,  blank=True, 	related_name='survey_responses_advisor', 	verbose_name=_('Asesor'))

		def __str__(self):
			return f"Respuesta de {self.student} a {self.survey.name}"

		class Meta:
			db_table = 'service_survey_respose_user'
			verbose_name = _('Respuesta de Encuesta')
			verbose_name_plural = _('Respuestas de Encuestas')