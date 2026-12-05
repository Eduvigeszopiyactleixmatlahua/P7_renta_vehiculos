"""Capa de aplicación: puerto único entre la UI y el servicio.

La UI (escritorio o web) SÓLO importa este módulo: recibe y entrega tipos
simples (``str``, ``int``, ``float``, ``dict``) y nunca toca ``sqlite3``.
"""
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from datetime import date, timedelta
from pathlib import Path

from ..eventos.oyentes import OyenteCola
from ..modelo.actor import Conductor, Nivel
from ..modelo.elemento import Vehiculo
from ..servicio.servicio import ServicioFlotilla

Fila = dict[str, str]

TIPOS: dict[str, str] = {
    "CMP": "Compacto (cilindrada_cc)",
    "SUV": "Suv (plazas)",
    "VAN": "Van (carga_kg)",
}
ESTADOS: tuple[str, ...] = ("ABIERTA", "EN_CURSO", "CERRADA", "CANCELADA")


class Controlador:
    """Adaptador de la UI: traduce eventos de interfaz a casos de uso."""

    def __init__(self, servicio: ServicioFlotilla) -> None:
        """Inicializa el controlador y suscribe un oyente de eventos al servicio."""
        self._s = servicio
        self.eventos = OyenteCola()
        servicio.suscribir(self.eventos)

    def vehiculos(self) -> list[Fila]:
        """Devuelve los vehículos ordenados por clave y formateados para la UI."""
        return [
            {
                "clave": e.clave,
                "tipo": e.tipo,
                "nombre": e.nombre,
                "precio": f"{e.precio_base:.2f}",
                "atributo": str(e.valor_atributo()),
            }
            for e in self._s.catalogo.ordenados("clave")
        ]

    def conductores(self) -> list[Fila]:
        """Devuelve los datos de los conductores registrados para su presentación."""
        return [
            {"clave": a.clave, "nombre": a.nombre, "correo": a.correo, "nivel": str(a.nivel)}
            for a in self._s.conductores()
        ]

    def contratos(self) -> list[Fila]:
        """Devuelve los contratos con su estado, número de líneas e importe total."""
        return [
            {
                "clave": t.clave,
                "conductor": t.conductor.nombre,
                "fecha": t.fecha.isoformat(),
                "estado": t.estado,
                "lineas": str(len(t.lineas)),
                "total": f"{t.total():.2f}",
            }
            for t in self._s.contratos()
        ]

    def alta_vehiculo(self, tipo: str, nombre: str, precio: float, valor: int) -> str:
        """Crea y registra un vehículo del tipo indicado y devuelve su clave."""
        e = Vehiculo.crear(tipo, nombre, precio, valor)
        self._s.registrar_vehiculo(e)
        return e.clave

    def alta_conductor(self, nombre: str, correo: str, nivel: str) -> str:
        """Crea y registra un conductor con el nivel indicado y devuelve su clave."""
        a = Conductor(nombre, correo, Nivel.desde_nombre(nivel))
        self._s.registrar_conductor(a)
        return a.clave

    def editar_vehiculo(
            self,
            clave: str,
            nombre: str,
            precio: float,
            valor: int
    ) -> None:
        """Delega la actualización de un vehículo al servicio."""
        self._s.editar_vehiculo(
            clave,
            nombre,
            precio,
            valor
        )

    def eliminar_vehiculo(self, clave: str) -> None:
        """Solicita la eliminación de un vehículo."""
        self._s.eliminar_vehiculo(clave)

    def editar_conductor(
            self,
            clave: str,
            nombre: str,
            correo: str,
            nivel: str
    ) -> None:
        """Delega la actualización de un conductor al servicio."""
        self._s.editar_conductor(
            clave,
            nombre,
            correo,
            nivel
        )

    def eliminar_conductor(self, clave: str) -> None:
        """Solicita la eliminación de un conductor."""
        self._s.eliminar_conductor(clave)

    def abrir(self, clave_conductor: str) -> str:
        """Abre un contrato para el conductor indicado y devuelve su clave."""
        return self._s.abrir(clave_conductor).clave

    def agregar(self, clave_contrato: str, clave_vehiculo: str, dias: int) -> None:
        """Delega al servicio la incorporación de una línea al contrato indicado."""
        self._s.agregar_linea(clave_contrato, clave_vehiculo, dias)

    def cambiar(self, clave_contrato: str, estado: str) -> None:
        """Solicita al servicio el cambio de estado del contrato indicado."""
        self._s.cambiar_estado(clave_contrato, estado)

    def revisar(self) -> tuple[int, int]:
        """Ejecuta una revisión y devuelve el número de cancelaciones y alertas."""
        return self._s.revisar()

    def respaldar(self, ruta: str | Path) -> int:
        """Solicita la generación de un respaldo de los contratos.

        Args:
            ruta (str | Path): Ubicación del archivo de respaldo.

        Returns:
            int: Cantidad de contratos incluidos en el respaldo.
        """
        return self._s.respaldar(ruta)

    def reportes(self) -> dict[str, str]:
        """Devuelve los reportes del servicio formateados para su presentación."""
        return {
            "Conteo por estado": str(self._s.conteo_por_estado()),
            "Ingresos por tipo": str(self._s.ingresos_por_tipo()),
            "Top vehiculos": str(self._s.top_vehiculos()),
            "Ticket promedio": f"{self._s.ticket_promedio():.2f}",
        }

    def pendientes(self) -> list[str]:
        """Eventos acumulados por otros hilos (se consumen en el hilo de la UI)."""
        return [f"{e}: {d}" for e, d in self.eventos.pendientes()]


def poblar_demo(servicio: ServicioFlotilla) -> None:
    """Datos mínimos exigidos: 6 vehiculos, 3 conductores y 4 contratos (una por estado)."""
    if servicio.catalogo.todos():
        return
    ejemplos = [
        Vehiculo.crear("CMP", "Nissan March", 550.0, 1600),
        Vehiculo.crear("CMP", "Kia Rio", 600.0, 1400),
        Vehiculo.crear("SUV", "Toyota RAV4", 1100.0, 5),
        Vehiculo.crear("SUV", "Kia Sorento", 1300.0, 7),
        Vehiculo.crear("VAN", "Nissan Urvan", 1400.0, 1200),
        Vehiculo.crear("VAN", "Ford Transit", 1600.0, 2000),
    ]
    for e in ejemplos:
        servicio.registrar_vehiculo(e)
    actores = [
        Conductor.desde_texto("Roberto Sánchez;roberto0@ejemplo.mx;BASICO"),
        Conductor.desde_texto("Laura Gómez;laura1@ejemplo.mx;PLATA"),
        Conductor.desde_texto("Constructora Ixtac;constructora2@ejemplo.mx;ORO"),
    ]
    for a in actores:
        servicio.registrar_conductor(a)
    abierta = servicio.abrir(actores[0].clave)
    servicio.agregar_linea(abierta.clave, ejemplos[0].clave, 1)
    en_curso = servicio.abrir(actores[1].clave)
    servicio.agregar_linea(en_curso.clave, ejemplos[2].clave, 2)
    servicio.cambiar_estado(en_curso.clave, "EN_CURSO")
    cerrada = servicio.abrir(actores[2].clave)
    servicio.agregar_linea(cerrada.clave, ejemplos[4].clave, 3)
    servicio.agregar_linea(cerrada.clave, ejemplos[1].clave, 1)
    servicio.cambiar_estado(cerrada.clave, "EN_CURSO")
    servicio.cambiar_estado(cerrada.clave, "CERRADA")
    cancelada = servicio.abrir(actores[0].clave)
    servicio.cambiar_estado(cancelada.clave, "CANCELADA")


def reloj_demo() -> date:
    """Reloj de ejemplo desplazado; útil para observar el monitor en la UI."""
    return date.today() + timedelta(days=ServicioFlotilla.PLAZO + 1)


@contextmanager
def crear_controlador(
        ruta_bd: str,
        demo: bool = False,
        periodo: float = 5.0,
        reloj: Callable[[], date] = date.today,
) -> Iterator[Controlador]:
    """Gestiona el ciclo de vida del controlador y del servicio.

    Args:
        ruta_bd (str): Ruta de la base de datos SQLite.
        demo (bool): Indica si se deben cargar datos
            de demostración.
        periodo (float): Intervalo en segundos entre
            las revisiones del monitor.
        reloj (Callable[[], date]): Función que proporciona
            la fecha utilizada por el servicio.

    Yields:
        Controlador: Controlador disponible para la interfaz.
    """
    with ServicioFlotilla(ruta_bd, reloj=reloj) as servicio:
        if demo:
            poblar_demo(servicio)

        controlador = Controlador(servicio)
        servicio.iniciar_monitor(periodo)
        yield controlador
