"""E15. Implementación de observadores de eventos del sistema.
Este módulo define la interfaz abstracta Oyente y sus
implementaciones concretas, utilizadas para recibir
notificaciones del servicio de renta de vehículos.

Implementa el patrón de diseño Observer para desacoplar
la lógica del servicio de los mecanismos utilizados
para almacenar y procesar eventos.

Incluye las siguientes clases:
    Oyente: Interfaz abstracta que establece el método
        notificar() para recibir acontecimientos.

    OyenteMemoria: Almacena las notificaciones recibidas
        en una lista, útil para pruebas y bitácoras.

    OyenteCola: Utiliza queue.Queue para intercambiar
        eventos de manera segura entre diferentes hilos.

Los eventos se representan mediante tuplas que contienen
el nombre del acontecimiento y su detalle.

Conceptos aplicados:
    - Programación orientada a objetos.
    - Abstracción mediante ABC.
    - Herencia y polimorfismo.
    - Patrón de diseño Observer.
    - Desacoplamiento entre servicio e interfaz.
    - Comunicación segura entre hilos mediante queue.Queue.
    - Estructura de datos FIFO.

Referencias:
    jerarquia07.py: Interfaz común mediante clases abstractas.
    queue.Queue: Biblioteca estándar de Python para el
        intercambio seguro de elementos entre hilos.
"""

import queue
from abc import ABC, abstractmethod


class Oyente(ABC):
    """Define la interfaz común de los observadores de eventos.

    Establece el contrato que deben implementar las clases
    que deseen recibir notificaciones de ServicioFlotilla.
    """

    @abstractmethod
    def notificar(self, evento: str, detalle: str) -> None:
        """Recibe una notificación generada por el servicio.

        Args:
            evento (str): Tipo de evento ocurrido, como
                ALTA, ESTADO, CANCELACION o ALERTA.
            detalle (str): Información asociada al evento.
        """
class OyenteMemoria(Oyente):
    """Almacena las notificaciones recibidas en memoria.

    Implementa la interfaz abstracta Oyente mediante
    el método notificar(), registrando los acontecimientos
    del sistema en una lista de tuplas.

    Conserva los eventos en el orden en que son recibidos,
    permitiendo consultar posteriormente su tipo y detalle.

    Es útil para realizar pruebas y mantener una bitácora
    temporal de las operaciones del servicio.

    Attributes:
        eventos (list[tuple[str, str]]): Lista que almacena
            los eventos recibidos junto con sus detalles.
    """

    def __init__(self) -> None:
        """Inicializa un observador que almacena eventos en memoria.

        Crea una lista vacía para registrar las notificaciones
        recibidas, conservando su tipo y detalle.
        """
        self.eventos: list[tuple[str, str]] = []

    def notificar(self, evento: str, detalle: str) -> None:
        """Almacena una notificación en la lista de eventos.

        Registra el tipo de evento y su detalle mediante
        una tupla, conservando el orden de recepción.

        Args:
            evento (str): Tipo de evento recibido.
            detalle (str): Información asociada al evento.
        """
        # TODO E15: implementar `OyenteMemoria.notificar`
        #raise NotImplementedError
        self.eventos.append((evento, detalle))

class OyenteCola(Oyente):
    """Administra notificaciones mediante una cola segura entre hilos.

    Implementa la interfaz Oyente utilizando queue.Queue
    para almacenar los eventos generados por el servicio.

    Permite que un hilo productor de eventos deposite
    notificaciones mientras otro hilo, como el de una
    interfaz de usuario, las recupera sin bloquearse.

    Utiliza el método notificar() para insertar eventos
    y pendientes() para extraer los elementos disponibles.

    La notificaciones se procesan siguiendo el orden
    FIFO (First In, First Out).

    Attributes:
        cola (queue.Queue[tuple[str, str]]): Cola segura
            que almacena los tipos de eventos y sus detalles.
    """

    def __init__(self) -> None:
        """Inicializa una cola segura para almacenar notificaciones.

        Crea una instancia de queue.Queue que permite
        intercambiar eventos entre diferentes hilos,
        conservando el orden FIFO de los elementos.
        """
        self.cola: queue.Queue[tuple[str, str]] = queue.Queue()

    def notificar(self, evento: str, detalle: str) -> None:
        """Agrega una notificación a la cola de eventos.

        Deposita el tipo de evento y su detalle como
        una tupla para que otro hilo pueda recuperarlos
        de manera segura.

        Args:
            evento (str): Tipo de evento recibido.
            detalle (str): Información asociada al evento.
        """
        # TODO E15: implementar `OyenteCola.notificar`
        #raise NotImplementedError
        self.cola.put((evento, detalle))

    def pendientes(self) -> list[tuple[str, str]]:
        """Extrae todos los eventos disponibles sin bloquear.

        Recupera las notificaciones almacenadas en la cola
        mediante get_nowait(), conservando su orden.

        Cuando la cola está vacía, captura queue.Empty
        y finaliza la extracción.

        Returns:
            list[tuple[str, str]]: Lista con los eventos
                recuperados. Devuelve una lista vacía
                si no existen eventos pendientes.
        """
        # TODO E15: implementar `OyenteCola.pendientes`
        #raise NotImplementedError
        eventos: list[tuple[str, str]] = []

        while True:
            try:
                eventos.append(self.cola.get_nowait())
            except queue.Empty:
                break

        return eventos
