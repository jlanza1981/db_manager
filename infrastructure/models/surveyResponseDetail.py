from django.db import models
from django.utils.translation import gettext_lazy as _
from infrastructure.models.baseModel import Modelo
from infrastructure.models.serviceSurveyQuestions import ServiceSurveyQuestions
from infrastructure.models.serviceSurveyQuestionsOptions import ServiceSurveyQuestionsOptions
from infrastructure.models.studentSurveyResponse import StudentSurveyResponse


class SurveyResponseDetail(Modelo):
	response = models.ForeignKey(StudentSurveyResponse, on_delete=models.PROTECT, related_name='details', verbose_name=_('Respuesta'))
	question = models.ForeignKey(ServiceSurveyQuestions, on_delete=models.PROTECT, related_name='response_details', verbose_name=_('Pregunta'))
	option_selected = models.ForeignKey(ServiceSurveyQuestionsOptions, on_delete=models.SET_NULL, null=True, blank=True, related_name='response_details_option', verbose_name=_('Opción Seleccionada'))
	open_response = models.TextField(null=True, blank=True, verbose_name=_('Respuesta (positive, negative, neutral)'))
	score = models.IntegerField(null=True, blank=True, verbose_name=_('Calificación'), help_text=_('Calificación otorgada por el estudiante (Ej. para NPS: 0-10)'))

	def __str__(self):
		return f"Respuesta a la pregunta {self.question.principal_question}"

	class Meta:
		db_table = 'service_survey_respose_user_detail'
		verbose_name = _('Detalle de Respuesta de Encuesta')
		verbose_name_plural = _('Detalles de Respuestas de Encuestas')