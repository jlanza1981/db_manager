from django.db import models
from django.utils.translation import gettext_lazy as _
from django.conf import settings


# Modelo renombrado en inglés manteniendo la misma tabla.
class UserProfile(models.Model):
    CATEGORY = (
        ('A', 'Muy probable que compre'),
        ('B', 'Probable que compre con condiciones'),
        ('C', 'Poco probable, requiere seguimiento'),
        ('D', 'Muy poco probable o no interesado'),
    )

    user = models.OneToOneField(settings.AUTH_USER_MODEL if hasattr(settings, 'AUTH_USER_MODEL') else 'core.User', on_delete=models.PROTECT, related_name='profile_analyzer')
    personal_score = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    academic_score = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    financial_score = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    total_score = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    category = models.CharField(max_length=1, choices=CATEGORY, blank=True, null=True)
    advisor_score = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    advisor_observations = models.TextField(blank=True, null=True)
    average = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user_id}:{self.total_score}"  # str para evitar problemas

    class Meta:
        db_table = 'usuario_perfilador'
        managed = False  # transicional hasta retirar legacy wrapper
        verbose_name = _('Perfilador de Usuario')
        verbose_name_plural = _('Perfiladores de Usuario')


