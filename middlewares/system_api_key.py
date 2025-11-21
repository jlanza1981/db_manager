from django.http import JsonResponse
from django.utils.deprecation import MiddlewareMixin
from core.models import System
from core.application.services import ApiKeySystemService

class SystemApiKeyMiddleware(MiddlewareMixin):
    """Security: valida X-System-Id y X-Api-Key para endpoint de login.
    Responsabilidad: Autenticación previa a credenciales de usuario (capa sistema/apikey).
    Solo actúa sobre: /core/auth/login
    """
    LOGIN_PATH_PREFIX = '/core/auth/login'

    def process_request(self, request):
        path = request.path.rstrip('/')
        if not path.startswith(self.LOGIN_PATH_PREFIX):
            return None
        system_id = request.headers.get('X-System-Id') or request.META.get('HTTP_X_SYSTEM_ID')
        api_key = request.headers.get('X-Api-Key') or request.META.get('HTTP_X_API_KEY')
        if not system_id or not api_key:
            return JsonResponse({'error': 'missing_headers', 'detail': 'X-System-Id y X-Api-Key requeridos'}, status=400)
        try:
            system = System.objects.get(pk=system_id)
        except System.DoesNotExist:
            return JsonResponse({'error': 'sistema_no_existe'}, status=404)
        if not ApiKeySystemService.verify(system, api_key):
            return JsonResponse({'error': 'api_key_invalida'}, status=401)
        request.system_validated = system
        return None

