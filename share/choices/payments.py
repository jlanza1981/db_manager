from django.utils.translation import gettext_lazy as _

PAYMENT_TYPES = (
    ('C', _('Costo Administrativo')),
    ('I', _('Inscripción')),
    ('A', _('Costo Administrativo e Inscripción')),
    ('E', _('Extension de Matricula')),
    ('M', _('Matricula')),
    ('B', _('Inscripción y Matricula')),
    ('T', _('Costo Administrativo, Inscripción y Matricula')),
    ('P', _('Abono de Matricula')),
    ('F', _('Inscripción con Abono de Matricula')),
    ('G', _('Costo e Inscripción con Abono de Matricula')),
    ('N', _('Abono de Adicionales')),
    ('O', _('Todo Excepto Costo')),
    ('K', _('Registro de HomeStay')),
    ('J', _('Inscripción y Registro de HomeStay')),
    ('L', _('Costo, Inscripción, Matricula y Registro de HomeStay')),
    ('R', _('Inscripción, Matricula y Registro de HomeStay ')),
    ('S', _('Matricula y Registro de HomeStay ')),
    ('U', _(' Adicionales completos')),
    ('D', _('Pago Total')),
    ('W', _('Inscripción, Matricula, Booking Fee y adicionales')),
    ('V', _('Abono de Matricula y adicionales')),
    ('Z', _('Costo con Abono de Matricula')),
)
STATUS_PAYMENT = (
    ('P', _('Pendiente')),
    ('D', _('Disponible')),
    ('A', _('Asignado a Cotizacion')),
)
EVENT_TYPES = (
    ('expomundo', _('Expomundo')),
)