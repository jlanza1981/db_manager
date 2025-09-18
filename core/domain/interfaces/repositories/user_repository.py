from __future__ import annotations
from typing import Protocol, runtime_checkable, Optional, Iterable, Any, Dict, TYPE_CHECKING

if TYPE_CHECKING:
    from core.models import User


@runtime_checkable
class IUserRepository(Protocol):
    """Contrato del repositorio de usuarios.
    Provee un API estable para la capa de aplicación, desacoplado del ORM.
    """

    model: Any

    # --- Lectura ---
    def get_by_id(self, user_id: Any) -> "User":
        ...

    def get_by_email(self, email: str) -> "User":
        ...

    def try_get_by_email(self, email: str) -> Optional["User"]:
        ...

    def list(self, *, activo: Optional[bool] = None, is_active: Optional[bool] = None) -> Iterable:
        ...

    # --- Escritura ---
    def create_user(self, *, email: str, password: Optional[str] = None, **extra_fields) -> "User":
        ...

    def create_superuser(self, *, email: str, password: str, **extra_fields) -> "User":
        ...

    def update_user(self, user: "User", **fields) -> "User":
        ...

    def set_password(self, user: "User", new_password: str, *, commit: bool = True) -> "User":
        ...

    def deactivate(self, user: "User", *, commit: bool = True) -> "User":
        ...

    def activate(self, user: "User", *, commit: bool = True) -> "User":
        ...

    # --- Utilidades ---
    def exists_email(self, email: str) -> bool:
        ...

    def as_dict(self, user: "User", *, include_sensitive: bool = False) -> Dict[str, Any]:
        ...


__all__ = ["IUserRepository"]

