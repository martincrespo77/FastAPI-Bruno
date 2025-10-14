# app/usuarios/schemas.py
# ------------------------------------------------------------
# Esquemas (DTOs) para la capa de ruteo con FastAPI.
# - UserCreateSchema: lo que llega en el body del POST.
# - UserDetailSchema: lo que devolvemos en las respuestas.
# Además, un from_domain() para mapear desde el dominio.
# ------------------------------------------------------------

from pydantic import BaseModel, Field
from typing import Optional
from .domain import Usuario  # Ajustá el import si tu dominio está en otro path

class UserCreateSchema(BaseModel):
    """
    DTO de entrada para crear usuarios.
    FastAPI lo usa para validar y parsear el body del POST.
    """
    nombre: str = Field(..., min_length=1, description="Nombre del usuario")
    edad: int = Field(..., ge=0, description="Edad del usuario")
    dinero: float = Field(..., ge=0, description="Saldo inicial del usuario")
    extranjero: bool = Field(False, description="Marca si el usuario es extranjero")


class UserDetailSchema(BaseModel):
    """
    DTO de salida para exponer datos de usuario de forma 'plana' y estable.
    Evitamos exponer objetos del dominio directamente.
    """
    nombre: str
    edad: int
    dinero: float
    puntos: int
    nivel: str               # exponemos solo el nombre del nivel (Bronce/Plata/Oro)
    extranjero: bool
    carrito_items: int       # cantidad de productos en el carrito
    total_carrito: float     # subtotal actual calculado por el dominio

    @staticmethod
    def from_domain(usuario: Usuario) -> "UserDetailSchema":
        """
        Adaptador: convierte un objeto de dominio Usuario a un DTO de detalle.
        - No muta el dominio.
        - Asegura tipos serializables (str, int, float, bool).
        """
        return UserDetailSchema(
            nombre=usuario.nombre,
            edad=usuario.edad,
            dinero=round(float(usuario.dinero), 2),
            puntos=int(usuario.puntos),
            nivel=usuario.nivel.nombre,           # del objeto Nivel del dominio
            extranjero=bool(usuario.extranjero),
            carrito_items=len(usuario.carrito),
            total_carrito=float(usuario.total_carrito()),
        )
