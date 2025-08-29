class Category:
    def __init__(self, model_instance):
        self._model = model_instance

    @property
    def nombre(self):
        return self._model.nombre

    @property
    def id(self):
        return self._model.id

    def children(self):
        return [Category(child) for child in self._model.objects.filter(categoria=self._model.pk)]

    def childrens(self, pk):
        return [Category(child) for child in self._model.objects.filter(categoria=pk)]

    def get_parent(self):
        if self._model.categoria:
            return Category(self._model.categoria).get_parent()
        else:
            return self

    def get_last_level(self):
        last = []
        for hijo in self.children():
            if len(hijo.children()) == 0:
                last.append(hijo)
            else:
                for subhijo in hijo.children():
                    if len(subhijo.children()) == 0:
                        last.append(subhijo)
                    else:
                        for nieto in subhijo.children():
                            if len(nieto.children()) == 0:
                                last.append(nieto)
        return last

    def serializable_object(self):
        obj = {'nombre': self.nombre, 'hijos': []}
        for hijo in self.children():
            obj['hijos'].append(hijo.serializable_object())
        return obj

    def get_base_category(self):
        return Category(self._model.objects.get(
            tipo=self._model.tipo, categoria=None, activo=True))

    def get_root_categories(self):
        return [Category(cat) for cat in self._model.objects.filter(categoria=None, activo=True)]

    def get_all_children(self, include_self=True):
        lista_hijos = []
        if include_self:
            lista_hijos.append(self)
        for categoria in self._model.objects.filter(categoria=self._model):
            _r = Category(categoria).get_all_children(include_self=True)
            if _r:
                lista_hijos.extend(_r)
        return lista_hijos

    def get_all_children_pk(self, include_self=True):
        lista_hijos = []
        if include_self:
            lista_hijos.append(self.id)
        for categoria in self._model.objects.filter(categoria=self._model):
            _r = Category(categoria).get_all_children_pk(include_self=True)
            if _r:
                lista_hijos.extend(_r)
        return lista_hijos

