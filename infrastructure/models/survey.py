from django.db import models
from django.utils.translation import gettext_lazy as _
from infrastructure.models.baseModel import Modelo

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

class Survey(Modelo):

    name = models.CharField(max_length=500, unique=True, verbose_name=_('Nombre de la Encuesta'))
    typeSurvey = models.CharField(max_length=50, choices=TYPESURVEY, blank=True, null=True,  verbose_name=_('Tipo de encuesta'))
    identifier = models.CharField(max_length=100, choices=IDENTIFIFIER, blank=True, null=True, verbose_name=_('Identificador de la encuesta'))
    respondida = models.BooleanField(default=False, null=False, blank=False, verbose_name=_('Respondida'))

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'survey'
        verbose_name = _('Encuesta')
        verbose_name_plural = _('Encuestas')