# app/usuarios/service.py
# ------------------------------------------------------------
# Capa de servicio para Usuario.
# - Mantiene un "repositorio" en memoria (lista) como hace productos.
# - Orquesta la construcción del dominio y el mapping a DTOs.
# - Si en el futuro pasás a DB, solo cambiás acá (router queda igual).
# ------------------------------------------------------------

from typing import List
from .domain import Usuario  # Ajustá el import si tu dominio está en otro path
from .schemas import UserCreateSchema, UserDetailSchema

class Service:
    def __init__(self):
        # "Base de datos" mock en memoria (igual que productos)
        self._users: List[Usuario] = []  # type: List[Usuario]

    def add_user(self, user: UserCreateSchema) -> UserDetailSchema:
        """
        Crea un Usuario del dominio a partir del DTO de entrada.
        - Setea puntos=0 por defecto.
        - Llama a actualizar_nivel() para mantener la invariante de negocio.
        - Persiste en la lista interna.
        - Devuelve el DTO de salida.
        """
        nuevo_usuario = Usuario(
            nombre=user.nombre,
            edad=user.edad,
            dinero=float(user.dinero),
            puntos=0,
            extranjero=bool(user.extranjero),
        )
        # Mantener coherencia de nivel con puntos actuales
        nuevo_usuario.actualizar_nivel()

        # Persistimos en nuestra "BD" mock
        self._users.append(nuevo_usuario)

        # Devolvemos el DTO listo para FastAPI
        return UserDetailSchema.from_domain(nuevo_usuario)

    def list_users(self) -> List[UserDetailSchema]:
        """
        Devuelve la lista de usuarios serializada a DTO.
        """
        return [UserDetailSchema.from_domain(u) for u in self._users]
