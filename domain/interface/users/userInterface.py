from abc import ABC, abstractmethod


class UserInterface(ABC):
    @abstractmethod
    def activar(self):
        pass

    @abstractmethod
    def desactivar(self):
        pass

    @abstractmethod
    def actualizar_datos(self, **kwargs):
        pass