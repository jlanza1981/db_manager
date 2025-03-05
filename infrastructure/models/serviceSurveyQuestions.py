from django.db import models
from django.utils.translation import gettext_lazy as _
from infrastructure.models.baseModel import Modelo
from infrastructure.models.survey import Survey


class ServiceSurveyQuestions(Modelo):
	encuesta = models.ForeignKey(Survey, related_name='questions', on_delete=models.PROTECT)
	principal_question = models.CharField(max_length=500, default='', verbose_name=_('Pregunta'))
	positive_question = models.CharField(max_length=500, blank=True, null=True,  verbose_name=_('Pregunta'))
	negative_question = models.CharField(max_length=500,  blank=True, null=True,  verbose_name=_('Pregunta'))
	pasive_question = models.CharField(max_length=500, blank=True, null=True,  verbose_name=_('Pregunta'))


	def __str__(self):
		return self.principal_question

	class Meta:
		db_table = 'service_survey_questions'
		verbose_name = _('Pregunta de la encuesta de servicio')
		verbose_name_plural = _('Preguntas de la encuesta de servicio')