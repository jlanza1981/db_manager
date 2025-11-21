from typing import Dict, Any

from django.contrib.auth import authenticate, get_user_model

from core.models import System
from core.application.services.jwtService import JwtService
from core.application.services.system_access_service import SystemAccessService, SystemAccessError

User = get_user_model()


class AuthService:
    def __init__(self, system_access_service, jwt_service):
        self.system_access_service = system_access_service
        self.jwt_service = jwt_service

    @staticmethod
    def login(
        email: str, password: str, system_id: int, api_key: str
    ) -> Dict[str, Any]:
        """Autentica usuario validando System + API Key mediante SystemAccessService.
        Retorna dict con success False y error (codigo) si falla alguna etapa.
        Errores posibles: missing_params, system_not_found, invalid_api_key, credenciales_invalidas, usuario_no_autorizado_sistema
        """
        try:
            system = SystemAccessService.assert_valid(system_id, api_key)
        except SystemAccessError as e:
            return {"success": False, "error": e.code}

        user = authenticate(email=email, password=password)
        if not user:
            return {"success": False, "error": "credenciales_invalidas"}

        if not system.tipos_usuario.filter(
            id__in=user.tipos_usuario.values_list("id", flat=True)
        ).exists():
            return {"success": False, "error": "usuario_no_autorizado_sistema"}

        token_jwt = JwtService.generate_token(user, system)
        return {
            "success": True,
            "user_id": user.id,
            "email": user.email,
            "system": system.id,
            "token": token_jwt,
        }

    @staticmethod
    def login_after_system(
        email: str, password: str, system: System
    ) -> Dict[str, Any]:
        """Autentica usuario ya con System validado externamente."""
        user = authenticate(email=email, password=password)
        if not user:
            return {"success": False, "error": "credenciales_invalidas"}

        if not system.tipos_usuario.filter(
            id__in=user.tipos_usuario.values_list("id", flat=True)
        ).exists():
            return {"success": False, "error": "usuario_no_autorizado_sistema"}

        token_jwt = JwtService.issue(user, system)
        return {
            "success": True,
            "user_id": user.id,
            "email": user.email,
            "system": system.id,
            "token": token_jwt,
        }
