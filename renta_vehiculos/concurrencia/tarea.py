"""Implementa tareas periódicas utilizando hilos de Python.

Define una clase abstracta que permite ejecutar trabajo
repetidamente en un hilo independiente y detenerlo de
manera cooperativa mediante threading.Event.

Referencias:
    thread07.py: Herencia de threading. Thread y método run.
    thread04.py: Coordinación mediante threading.Event.
    thread01.py: Sincronización y espera mediante join.
"""

import threading
from abc import ABC, abstractmethod


class TareaPeriodica(threading.Thread, ABC):
    """Representa un hilo que ejecuta una tarea periódicamente.

    Combina el comportamiento de threading. Thread con
    una clase abstracta para definir tareas personalizadas.

    Utiliza un evento de sincronización para solicitar
    su detención sin interrumpir bruscamente el hilo.

    Attributes:
        _periodo (float): Intervalo entre ejecuciones,
            expresado en segundos.
        _evento_detener (threading.Event): Evento que comunica la solicitud de detención.
    """

    def __init__(self, periodo: float, nombre: str = "tarea") -> None:
        """Inicializa una tarea periódica ejecutada en un hilo.

        Configura el hilo mediante el constructor de la clase
        padre, almacena el intervalo entre ejecuciones y crea
        un evento para controlar su detención cooperativa.

        Args:
            periodo (float): Intervalo entre ejecuciones
                expresado en segundos. Debe ser mayor que cero.
            nombre (str): Nombre identificador del hilo.
                por defecto, "tarea"

        Raises:
            ValueError: Si el periodo es menor o igual a cero.
        """
        # TODO E12: implementar `TareaPeriodica.__init__`
        #raise NotImplementedError
        if periodo  <=0:
            raise ValueError("El periodo debe ser mayor que cero")

        super().__init__(name=nombre, daemon = True)

        self._periodo = periodo
        self._evento_detener = threading.Event()

    def run(self) -> None:
        """Ejecuta periódicamente la tarea hasta recibir una señal de detención.

        Mantiene un ciclo que invoca el método ejecutar() y
        espera el intervalo establecido entre ejecuciones.

        Utiliza threading.Event para detectar solicitudes de
        detención sin realizar una espera activa.
        """
        # TODO E12: implementar `TareaPeriodica.run`
        #raise NotImplementedError
        while not self._evento_detener.is_set():
            self.ejecutar()
            self._evento_detener.wait(self._periodo)

    def detener(self, espera: float = 2.0) -> None:
        """Solicita la detención cooperativa de la tarea periódica.

        Activa si el evento de detención para que el ciclo del
        método run() pueda finalizar de manera controlada.

        Si el hilo se encuentra activo, espera su finalización
        durante el tiempo máximo indicado.

        Args:
            espera (float): Tiempo máximo de espera en segundos
                para que finalice el hilo. Por defecto, 2.0
        """
        # TODO E12: implementar `TareaPeriodica.detener`
        #raise NotImplementedError
        self._evento_detener.set()

        if self.is_alive():
            self.join(timeout=espera)

    @abstractmethod
    def ejecutar(self) -> None:
        """Define el trabajo que se realizará en cada ciclo.

        las subclases concretas deben implementar este método
        para establecer las operaciones periódicas que
        ejecutará el hilo
        """
