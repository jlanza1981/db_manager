class BlogPostsEntity:
    def __init__(self, model_instance):
        self._model = model_instance

    @property
    def titulo(self):
        return self._model.titulo

    @property
    def id(self):
        return self._model.id

    def get_previous_post(self):
        try:
            return BlogPostsEntity(self._model.get_previous_by_fecha_publicacion(estado__gte=2))
        except Exception:
            return None

    def get_next_post(self):
        try:
            return BlogPostsEntity(self._model.get_next_by_fecha_publicacion(estado__gte=2))
        except Exception:
            return None