from django.core.management.base import BaseCommand, CommandError

from core.models import System
from core.application.services import ApiKeySystemService

class Command(BaseCommand):
    help = "Genera una API Key para un System y muestra la clave completa solo una vez"

    def add_arguments(self, parser):
        parser.add_argument('--system-id', type=int, required=True, help='ID del System')
        parser.add_argument('--name', type=str, required=False, help='Etiqueta opcional de la clave')
        parser.add_argument('--expires-hours', type=int, required=False, help='Horas hasta expiración')

    def handle(self, *args, **options):
        system_id = options['system_id']
        name = options.get('name')
        expires_hours = options.get('expires_hours')
        try:
            system = System.objects.get(pk=system_id)
        except System.DoesNotExist:
            raise CommandError(f'System {system_id} no existe')

        generated = ApiKeySystemService.generate(system, name=name, expires_in_hours=expires_hours)
        self.stdout.write(self.style.SUCCESS('API Key generada (guardar ahora, no se mostrará de nuevo):'))
        self.stdout.write(generated.key)
        self.stdout.write('Prefix: ' + generated.prefix)
        if generated.expires_at:
            self.stdout.write('Expira en: ' + generated.expires_at)

