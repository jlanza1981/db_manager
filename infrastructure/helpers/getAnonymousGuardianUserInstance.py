from infrastructure.models.users import Usuarios


def get_anonymous_guardian_user_instance(user):
    user, _ = Usuarios.objects.get_or_create(email='anonymoususer')
    return user