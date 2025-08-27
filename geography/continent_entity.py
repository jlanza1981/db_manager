from geography.models import Continent

class ContinentEntity:
    def __init__(self, model_instance):
        self._model = model_instance

    @property
    def name(self):
        return self._model.name

    @property
    def id(self):
        return self._model.id

    def __str__(self):
        return str(self._model)

