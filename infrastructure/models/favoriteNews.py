from django.db import models
from django.utils.translation import gettext_lazy as _

from infrastructure.models.baseModel import Modelo
from infrastructure.models.blogPosts import BlogPost
from infrastructure.models.users import Usuarios


class FavoritoNoticias(Modelo):
	usuario = models.ForeignKey(Usuarios, on_delete=models.CASCADE)
	noticia = models.ForeignKey(BlogPost, on_delete=models.CASCADE)

	class Meta:
		db_table = 'favorito_noticia'
		verbose_name = _('Favorito de Noticia')
		verbose_name_plural = _('Favoritos de Noticias')