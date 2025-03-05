from django.db import models
from django.utils.translation import gettext_lazy as _
from infrastructure.models.baseModel import Modelo
from infrastructure.models.serviceSurveyQuestions import ServiceSurveyQuestions


class ServiceSurveyQuestionsOptions(Modelo):
	serviceSurveyQuestions = models.ForeignKey(ServiceSurveyQuestions, related_name='options',  on_delete=models.PROTECT)
	option = models.CharField(max_length=500,default='', verbose_name=_('Opción de la Pregunta'))

	def __str__(self):
		return self.option

	class Meta:
		db_table = 'service_survey_questions_options'
		verbose_name = _('Opcion de la Pregunta de la encuesta de servicio')
		verbose_name_plural = _('Opciones de las Preguntas de la encuesta de servicio')