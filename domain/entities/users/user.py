
from typing import Optional, List
from datetime import date, datetime
from domain.interface.users.userInterface import  UserInterface

class User(UserInterface):
    def __init__(
            self,
            id: int,
            nombre: str,
            apellido: Optional[str],
            email: str,
            dni: Optional[str],
            cod_cliente_web: Optional[str],
            pasaporte: Optional[str],
            genero: Optional[str],
            nacimiento: Optional[date],
            direccion: Optional[str],
            telefono: Optional[str],
            telefono_movil: Optional[str],
            foto: Optional[str],
            pais: Optional[str],
            ciudad: Optional[str],
            activo: bool,
            token: Optional[str],
            origen: str,
            referido: Optional['Usuario'],
            is_jefe_oficina: bool,
            oficina: Optional[str],
            cargo: Optional[str],
            pagar_matricula: bool,
            tipo_asesor: List[str],
            meta: Optional[int],
            date_joined: datetime,
            recibe_noticias: bool
    ):
        self.id = id
        self.nombre = nombre
        self.apellido = apellido
        self.email = email
        self.dni = dni
        self.cod_cliente_web = cod_cliente_web
        self.pasaporte = pasaporte
        self.genero = genero
        self.nacimiento = nacimiento
        self.direccion = direccion
        self.telefono = telefono
        self.telefono_movil = telefono_movil
        self.foto = foto
        self.pais = pais
        self.ciudad = ciudad
        self.activo = activo
        self.token = token
        self.origen = origen
        self.referido = referido
        self.is_jefe_oficina = is_jefe_oficina
        self.oficina = oficina
        self.cargo = cargo
        self.pagar_matricula = pagar_matricula
        self.tipo_asesor = tipo_asesor
        self.meta = meta
        self.date_joined = date_joined
        self.recibe_noticias = recibe_noticias

    def activar(self):
        self.activo = True

    def desactivar(self):
        self.activo = False

    def actualizar_datos(self, **kwargs):
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"