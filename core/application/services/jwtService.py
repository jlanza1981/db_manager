from django.contrib.auth import get_user_model

from .jwtService import JwtService
from core.models import System

User = get_user_model()

class JwtService:
    @staticmethod
    def generate_user_token(user: User, system: System, exp_minutes: int | None = None) -> str:
        # Emite un JWT para un usuario y un sistema dado.
        return JwtService.generate_token(user, system, exp_minutes)

    @staticmethod
    def decode_token(token: str) -> dict | None:
        # Decodifica sin mapear a dominio. Devuelve `payload` o `None`.
        return JwtService.decode_token(token)
   # def verify_token(token: str) -> Dict[str, Any]:


