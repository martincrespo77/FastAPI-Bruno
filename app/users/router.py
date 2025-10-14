# app/usuarios/router.py
# ----------------------------------------------------------
# Router HTTP (capa de ruteo/controlador) para recursos Usuario.
# Mantiene el mismo "look & feel" que tu router de productos:
#   - Usa APIRouter
#   - Instancia un Service interno
#   - Registra rutas con add_api_route
# ----------------------------------------------------------

from fastapi import APIRouter, HTTPException
from typing import List
from .service import Service
from .schemas import UserCreateSchema, UserDetailSchema

class Router:
    def __init__(self):
        # Prefijo y metadatos (coincide estilo productos)
        self._router = APIRouter(
            prefix="/usuarios",
            tags=["usuarios"],
            responses={404: {"description": "Not found"}},
        )
        self._service = Service()

        # Rutas (endpoints) registradas explicitamente
        self._router.add_api_route("/", self.list_users, methods=["GET"], response_model=List[UserDetailSchema])
        self._router.add_api_route("/", self.create_user, methods=["POST"], response_model=UserDetailSchema)
        self._router.add_api_route("/{nombre}", self.get_user, methods=["GET"], response_model=UserDetailSchema)
        self._router.add_api_route("/{nombre}", self.delete_user, methods=["DELETE"], status_code=204)

    # ------------ Handlers ------------

    def list_users(self) -> List[UserDetailSchema]:
        # GET /usuarios -> lista todos
        print("Listing users")
        return self._service.list_users()

    def get_user(self, nombre: str) -> UserDetailSchema:
        # GET /usuarios/{nombre} -> detalle por nombre (clave)
        try:
            return self._service.get_user(nombre)
        except KeyError as e:
            # 404 si no existe
            raise HTTPException(status_code=404, detail=str(e))

    def create_user(self, user: UserCreateSchema) -> UserDetailSchema:
        # POST /usuarios -> crea uno
        print("Creating user:", user)
        try:
            return self._service.create_user(user)
        except ValueError as e:
            # 400 si ya existe
            raise HTTPException(status_code=400, detail=str(e))

    def delete_user(self, nombre: str) -> None:
        # DELETE /usuarios/{nombre} -> elimina
        print("Deleting user:", nombre)
        try:
            self._service.delete_user(nombre)
            # 204 No Content (sin body) ya lo configuramos en add_api_route
            return None
        except KeyError as e:
            raise HTTPException(status_code=404, detail=str(e))

    def get_router(self) -> APIRouter:
        # Exponemos el APIRouter para incluir en el app principal
        return self._router
