"""E13. Repositorios SQLite con SQL explícito y mapeo de filas.

Referencias: jerarquia06.py (contrato abstracto), elemento.py
(reconstrucción polimórfica con ``Vehiculo.crear``).
"""

import sqlite3
from abc import ABC, abstractmethod
from datetime import date

from ..modelo.actor import Conductor, Nivel
from ..modelo.elemento import Vehiculo
from ..modelo.transaccion import Contrato
from .conexion import transaccion


class Repositorio[T](ABC):
    """Contrato genérico de repositorio (la anotación ``[T]`` es sólo de tipos)."""

    def __init__(self, con: sqlite3.Connection) -> None:
        self._con = con

    @abstractmethod
    def guardar(self, objeto: T) -> None:
        """Inserta o actualiza (upsert)."""

    @abstractmethod
    def obtener(self, clave: str) -> T | None:
        """Busca por clave."""

    @abstractmethod
    def todos(self) -> list[T]:
        """Recupera todos."""

    @abstractmethod
    def _mapear(self, fila: sqlite3.Row) -> T:
        """Convierte una fila en objeto."""


class RepositorioVehiculo(Repositorio[Vehiculo]):
    """Persistencia de vehiculos (los tres subtipos en una tabla)."""

    _UPSERT = (
        "INSERT INTO vehiculos (clave, tipo, nombre, precio_base, atributo) "
        "VALUES (?, ?, ?, ?, ?) "
        "ON CONFLICT(clave) DO UPDATE SET nombre = excluded.nombre, "
        "precio_base = excluded.precio_base, atributo = excluded.atributo"
    )

    @staticmethod
    def _parametros(e: Vehiculo) -> tuple[str, str, str, float, int]:
        return (e.clave, e.tipo, e.nombre, e.precio_base, e.valor_atributo())

    def guardar(self, objeto: Vehiculo) -> None:
        # TODO E13: implementar `RepositorioVehiculo.guardar`
        raise NotImplementedError

    def guardar_varios(self, objetos: list[Vehiculo]) -> None:
        """Inserción masiva con ``executemany``."""
        # TODO E13: implementar `RepositorioVehiculo.guardar_varios`
        raise NotImplementedError

    def obtener(self, clave: str) -> Vehiculo | None:
        # TODO E13: implementar `RepositorioVehiculo.obtener`
        raise NotImplementedError

    def todos(self) -> list[Vehiculo]:
        # TODO E13: implementar `RepositorioVehiculo.todos`
        raise NotImplementedError

    def _mapear(self, fila: sqlite3.Row) -> Vehiculo:
        """Reconstrucción polimórfica por la columna ``tipo``."""
        # TODO E13: implementar `RepositorioVehiculo._mapear`
        raise NotImplementedError


class RepositorioConductor(Repositorio[Conductor]):
    """Persistencia de conductores."""

    def guardar(self, objeto: Conductor) -> None:
        # TODO E13: implementar `RepositorioConductor.guardar`
        raise NotImplementedError

    def obtener(self, clave: str) -> Conductor | None:
        # TODO E13: implementar `RepositorioConductor.obtener`
        raise NotImplementedError

    def todos(self) -> list[Conductor]:
        # TODO E13: implementar `RepositorioConductor.todos`
        raise NotImplementedError

    def _mapear(self, fila: sqlite3.Row) -> Conductor:
        # TODO E13: implementar `RepositorioConductor._mapear`
        raise NotImplementedError


class RepositorioContrato(Repositorio[Contrato]):
    """Persistencia de contratos y sus líneas (composición)."""

    def __init__(
        self,
        con: sqlite3.Connection,
        repo_vehiculos: RepositorioVehiculo,
        repo_conductores: RepositorioConductor,
    ) -> None:
        super().__init__(con)
        self._repo_vehiculos = repo_vehiculos
        self._repo_conductores = repo_conductores

    def guardar(self, objeto: Contrato) -> None:
        """Upsert de la transacción y reemplazo de sus líneas en UNA transacción."""
        # TODO E13: implementar `RepositorioContrato.guardar`
        raise NotImplementedError

    def obtener(self, clave: str) -> Contrato | None:
        # TODO E13: implementar `RepositorioContrato.obtener`
        raise NotImplementedError

    def todos(self) -> list[Contrato]:
        # TODO E13: implementar `RepositorioContrato.todos`
        raise NotImplementedError

    def _mapear(self, fila: sqlite3.Row) -> Contrato:
        """Reconstruye la transacción, su conductor y sus líneas."""
        # TODO E13: implementar `RepositorioContrato._mapear`
        raise NotImplementedError
