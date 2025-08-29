from django.utils.translation import gettext_lazy as _

APPOINTMENT_STATUS_CHOICES = (
    ('', _('Seleccione')),
    ('S', _('Asignado')),
    ('R', _('Rechazado')),
    ('P', _('Pendiente')),
    ('C', _('Cerrado'))
)
CREDENTIAL_CHOICES = (
    (_(''), _('Seleccione')),
    (_('Diplomado de 2 años'), _('Diploma de 2 años')),
    (_('Diploma Avanzado 3 años'), _('Diploma Avanzado 3 años')),
    (_('Licenciaturas'), _(' Licenciaturas')),
    (_('Postgrados y/o Maestrías'), _('Postgrados y/o Maestrías'))
)
CONTACT_METHOD_CHOICES = (
    ('', _('Seleccione')),
    ('Email', _('Email')),
    ('Llamada Teléfonica', _('Llamada Teléfonica')),
    ('Whatsapp', _('Whatsapp'))
)
TRAVEL_PLAN_CHOICES = (
    ('', _('Seleccione')),
    ('Lo antes posible', _('Lo antes posible')),
    ('Antes de un año', _('Antes de un año')),
    ('Después de un año', _('Después de un año')),
    ('No tengo planes específicos de viaje', _('No tengo planes específicos de viaje'))
)

ACHIEVED_CHOICES = (
    ('', _('Seleccione')),
    ('Graduado', _('GRADUADO')),
    ('Estudiando', _('ESTUDIANDO')),
    ('Otro', _('OTRO'))
)
WORKING_CHOICES = (
    ('', _('Seleccione')),
    ('si', _('SI')),
    ('no', _('NO'))
)

PAY_STUDY_CHOICES = (
    ('', _('Seleccione')),
    ('Ahorros-Personales', _('Ahorros personales')),
    ('Apoyo familiar', _('Apoyo familiar')),
    ('Credito', _('Crédito de un banco'))
)

STATUS_OPPORTUNITY_CHOICE = (
    ('P', _('Oportunidad')),
    ('O', _('Prospecto')),
    ('T', _('Tramite')),
    ('C', _('Concretado')),
    ('R', _('Cerrada')),
)
PAYMENT_STATUS_RECORDS_CHOICE = (
    ('P', 'PENDIENTE'),
    ('L', 'VENTA COMPLETADA'),
    ('C', 'VENTA CANCELADA'),
)
PROGRAM_TYPE_CHOICE = (
    ('', 'Seleccione'),
    ('Bachelor Degree (4y)', 'Bachelor Degree (4y)'),
    ('Degree (3y)', 'Degree (3y)'),
    ('Diploma (2y)', 'Diploma (2y)'),
    ('High School', 'High School'),
    ('Language Program', 'Language Program'),
    ('Maestría', 'Maestría'),
    ('Post Graduate Certificate (1y)', 'Post Graduate Certificate (1y)'),
    ('Postgraduate Certificate (2Y)', 'Postgraduate Certificate (2Y)'),
    ('Summer Camp', 'Summer Camp'),
    ('No Asignado', 'No Asignado'),
)
PAYMENT_METHOD_CHOICE = (
    ('', 'Seleccione'),
    ('Directo', 'Directo'),
    ('Applyboard', 'Applyboard'),
    ('Canadian Edge', 'Canadian Edge'),
)
TRAVEL_DOCUMENT_STATUS_CHOICE = (
    ('A', 'Aprobado'),
    ('P', 'Pendiente'),
    ('E', 'Eliminado')
)
TYPE_TRAVEL_DOCUMENT_CHOICE = (
    ('E', 'Enviado'),
    ('R', 'Recibido'),
)
FORMAT_CHOICES = (
    ('reporte', _('Reporte')),
    ('grafico', _('Gráfico')),
    ('todos', _('Todos')),
)
STATUS_APPOINTMENT_ACADEMIC_CHOICES = (
    ('P', _('Pendiente')),
    ('A', _('Aprobado')),
    ('R', _('Reprobado')),
    ('I', _('Inactivo'))
)
STATUS_EXTERNAL_QUOTATION_CHOICES = (
    ('S', _('Asociada')),
    ('R', _('Rechazada')),
    ('P', _('Pendiente')),
    ('C', _('Cerrada'))
)
FOLLOW_TYPE_CHOICES = (
    ('E', 'Estatus'),
    ('S', 'Seguimiento'),
)