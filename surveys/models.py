from django.db import models
from django.utils.translation import gettext_lazy as _
from core.models import BaseModel

# NOTA: Estos modelos fueron migrados desde infrastructure.models.*
# Se mantienen los mismos db_table para no alterar el esquema existente.
# Mientras existan migraciones previas en la app infrastructure que crean estas tablas,
# se marca managed = False aquí para evitar conflictos de migraciones.
# Paso futuro: generar migraciones de transferencia (RunSQL / RenameModel) si se desea que surveys administre.

TYPESURVEY = (
    ('nps', _('NPS')),
    ('abierta', _('Abierta')),
)
IDENTIFIFIER = (
    ('initial', _('Encuesta Inicial')),
    ('follow_up', _('Encuesta de Seguimiento')),
    ('post_asesoria', _('Post Asesoria')),
    ('final', _('Encuesta Final')),
)

class Survey(BaseModel):
    name = models.CharField(max_length=500, unique=True, verbose_name=_('Nombre de la Encuesta'))
    typeSurvey = models.CharField(max_length=50, choices=TYPESURVEY, blank=True, null=True, verbose_name=_('Tipo de encuesta'))
    identifier = models.CharField(max_length=100, choices=IDENTIFIFIER, blank=True, null=True, verbose_name=_('Identificador de la encuesta'))
    respondida = models.BooleanField(default=False, verbose_name=_('Respondida'))

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'survey'
        verbose_name = _('Encuesta')
        verbose_name_plural = _('Encuestas')

class ServiceSurveyQuestions(BaseModel):
    encuesta = models.ForeignKey('surveys.Survey', related_name='questions', on_delete=models.PROTECT)
    principal_question = models.CharField(max_length=500, default='', verbose_name=_('Pregunta'))
    positive_question = models.CharField(max_length=500, blank=True, null=True, verbose_name=_('Pregunta'))
    negative_question = models.CharField(max_length=500, blank=True, null=True, verbose_name=_('Pregunta'))
    pasive_question = models.CharField(max_length=500, blank=True, null=True, verbose_name=_('Pregunta'))

    def __str__(self):
        return self.principal_question

    class Meta:
        db_table = 'service_survey_questions'
        verbose_name = _('Pregunta de la encuesta de servicio')
        verbose_name_plural = _('Preguntas de la encuesta de servicio')

class ServiceSurveyQuestionsOptions(BaseModel):
    serviceSurveyQuestions = models.ForeignKey('surveys.ServiceSurveyQuestions', related_name='options', on_delete=models.PROTECT)
    option = models.CharField(max_length=500, default='', verbose_name=_('Opción de la Pregunta'))

    def __str__(self):
        return self.option

    class Meta:
        db_table = 'service_survey_questions_options'
        verbose_name = _('Opcion de la Pregunta de la encuesta de servicio')
        verbose_name_plural = _('Opciones de las Preguntas de la encuesta de servicio')

class StudentSurveyResponse(BaseModel):
    student = models.ForeignKey('core.Usuarios', on_delete=models.PROTECT, related_name='survey_responses', verbose_name=_('Estudiante'))
    survey = models.ForeignKey('surveys.Survey', on_delete=models.PROTECT, related_name='responses', verbose_name=_('Encuesta'))
    advisor = models.ForeignKey('core.Usuarios', on_delete=models.SET_NULL, null=True, blank=True, related_name='survey_responses_advisor', verbose_name=_('Asesor'))

    def __str__(self):
        return f"Respuesta de {self.student} a {self.survey.name}"

    class Meta:
        db_table = 'service_survey_respose_user'
        verbose_name = _('Respuesta de Encuesta')
        verbose_name_plural = _('Respuestas de Encuestas')

class SurveyResponseDetail(BaseModel):
    response = models.ForeignKey('surveys.StudentSurveyResponse', on_delete=models.PROTECT, related_name='details', verbose_name=_('Respuesta'))
    question = models.ForeignKey('surveys.ServiceSurveyQuestions', on_delete=models.PROTECT, related_name='response_details', verbose_name=_('Pregunta'))
    option_selected = models.ForeignKey('surveys.ServiceSurveyQuestionsOptions', on_delete=models.SET_NULL, null=True, blank=True, related_name='response_details_option', verbose_name=_('Opción Seleccionada'))
    open_response = models.TextField(null=True, blank=True, verbose_name=_('Respuesta (positive, negative, neutral)'))
    score = models.IntegerField(null=True, blank=True, verbose_name=_('Calificación'), help_text=_('Calificación otorgada por el estudiante (Ej. para NPS: 0-10)'))

    def __str__(self):
        return f"Respuesta a la pregunta {self.question.principal_question}"

    class Meta:
        db_table = 'service_survey_respose_user_detail'
        verbose_name = _('Detalle de Respuesta de Encuesta')
        verbose_name_plural = _('Detalles de Respuestas de Encuestas')
