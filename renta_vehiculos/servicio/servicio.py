"""E15–E16 y E12. Fachada única del dominio Renta de vehículos.

Referencias: p23_contexto3.py (``__enter__``/``__exit__``), jerarquia13.py
(clase anidada ``Monitor``), thread07.py (hilo como clase), construccion09.py.
"""

import threading
from collections.abc import Callable
from datetime import date
from pathlib import Path
from types import TracebackType
from typing import ClassVar

from ..concurrencia.tarea import TareaPeriodica
from ..eventos.oyentes import Oyente
from ..modelo.actor import Conductor
from ..modelo.catalogo import Flotilla
from ..modelo.elemento import Vehiculo
from ..modelo.transaccion import Contrato
from ..persistencia import respaldo
from ..persistencia.conexion import abrir
from ..persistencia.repositorios import (
    RepositorioConductor,
    RepositorioContrato,
    RepositorioVehiculo,
)


class ServicioFlotilla:
    """Fachada: casos de uso, eventos, monitor y reportes."""

    PLAZO: ClassVar[int] = 7
    """Días máximos que una contrato puede permanecer EN_CURSO."""

    class Monitor(TareaPeriodica):
        """Hilo vigilante: clase anidada con referencia explícita a su servicio."""

        def __init__(self, servicio: "ServicioFlotilla", periodo: float) -> None:
            # TODO E12: implementar `ServicioFlotilla.Monitor.__init__`
            raise NotImplementedError

        def ejecutar(self) -> None:
            # TODO E12: implementar `ServicioFlotilla.Monitor.ejecutar`
            raise NotImplementedError

    def __init__(
        self,
        ruta_bd: str = ":memory:",
        reloj: Callable[[], date] = date.today,
    ) -> None:
        """``reloj`` inyectable para pruebas deterministas."""
        self._ruta_bd = ruta_bd
        self._reloj = reloj
        self._oyentes: list[Oyente] = []
        self._candado = threading.Lock()
        self._monitor: ServicioFlotilla.Monitor | None = None
        self.catalogo = Flotilla()

    # ---------------------------------------------------------------- ciclo de vida
    def __enter__(self) -> "ServicioFlotilla":
        # TODO E15: implementar `ServicioFlotilla.__enter__`
        raise NotImplementedError

    def __exit__(
        self,
        tipo: type[BaseException] | None,
        valor: BaseException | None,
        traza: TracebackType | None,
    ) -> None:
        # TODO E15: implementar `ServicioFlotilla.__exit__`
        raise NotImplementedError

    # ---------------------------------------------------------------- eventos
    def suscribir(self, oyente: Oyente) -> None:
        # TODO E15: implementar `ServicioFlotilla.suscribir`
        raise NotImplementedError

    def _emitir(self, evento: str, detalle: str) -> None:
        # TODO E15: implementar `ServicioFlotilla._emitir`
        raise NotImplementedError

    # ---------------------------------------------------------------- casos de uso
    def registrar_vehiculo(self, vehiculo: Vehiculo) -> None:
        # TODO E15: implementar `ServicioFlotilla.registrar_vehiculo`
        raise NotImplementedError

    def registrar_conductor(self, conductor: Conductor) -> None:
        # TODO E15: implementar `ServicioFlotilla.registrar_conductor`
        raise NotImplementedError

    def conductores(self) -> list[Conductor]:
        # TODO E15: implementar `ServicioFlotilla.conductores`
        raise NotImplementedError

    def abrir(self, clave_conductor: str) -> Contrato:
        """Abre una contrato con la fecha del reloj inyectado."""
        # TODO E15: implementar `ServicioFlotilla.abrir`
        raise NotImplementedError

    def agregar_linea(self, clave_contrato: str, clave_vehiculo: str, dias: int) -> Contrato:
        # TODO E15: implementar `ServicioFlotilla.agregar_linea`
        raise NotImplementedError

    def cambiar_estado(self, clave_contrato: str, nuevo: str) -> Contrato:
        # TODO E15: implementar `ServicioFlotilla.cambiar_estado`
        raise NotImplementedError

    def contratos(self, estado: str | None = None) -> list[Contrato]:
        """Todas o sólo las del estado indicado."""
        # TODO E15: implementar `ServicioFlotilla.contratos`
        raise NotImplementedError

    def _requerir(self, clave: str) -> Contrato:
        # TODO E15: implementar `ServicioFlotilla._requerir`
        raise NotImplementedError

    # ---------------------------------------------------------------- monitor
    def revisar(self) -> tuple[int, int]:
        """Reglas del monitor; devuelve (canceladas, alertas emitidas).

        1. ABIERTA sin líneas con antigüedad >= 1 día → CANCELADA.
        2. EN_CURSO con antigüedad > PLAZO y sin alerta previa → alerta ÚNICA
           (el indicador ``alertada`` se persiste).
        """
        # TODO E12: implementar `ServicioFlotilla.revisar`
        raise NotImplementedError

    def iniciar_monitor(self, periodo: float = 60.0) -> None:
        # TODO E12: implementar `ServicioFlotilla.iniciar_monitor`
        raise NotImplementedError

    def detener_monitor(self) -> None:
        # TODO E12: implementar `ServicioFlotilla.detener_monitor`
        raise NotImplementedError

    @property
    def monitor(self) -> "ServicioFlotilla.Monitor | None":
        return self._monitor

    # ---------------------------------------------------------------- respaldo
    def respaldar(self, ruta: str | Path) -> int:
        # TODO E14: implementar `ServicioFlotilla.respaldar`
        raise NotImplementedError

    # ---------------------------------------------------------------- reportes
    def conteo_por_estado(self) -> dict[str, int]:
        """Número de contratos por estado (los 4 estados siempre presentes)."""
        # TODO E16: implementar `ServicioFlotilla.conteo_por_estado`
        raise NotImplementedError

    def ingresos_por_tipo(self) -> dict[str, float]:
        """Suma de importes de contratos CERRADAS agrupada por tipo de vehiculo."""
        # TODO E16: implementar `ServicioFlotilla.ingresos_por_tipo`
        raise NotImplementedError

    def top_vehiculos(self, n: int = 3) -> list[tuple[str, int]]:
        """Los ``n`` vehiculos más usados (clave, días acumulados), descendente."""
        # TODO E16: implementar `ServicioFlotilla.top_vehiculos`
        raise NotImplementedError

    def ticket_promedio(self) -> float:
        """Promedio del total de las contratos CERRADAS (0.0 si no hay)."""
        # TODO E16: implementar `ServicioFlotilla.ticket_promedio`
        raise NotImplementedError
