"""E12, E15 Y E16. Fachada del dominio Renta de Vehículos.

Este módulo define la clase Servicio Flotilla, encargada
de centralizar las operaciones principales del sistema de renta,
la gestión de contratos, la emisión de eventos y la supervisión
periódica de las transacciones.

En el TODO E12 se implementa un monitor de concurrencia
mediante una clase anidada llamada Monitor, que hereda de
TareaPeriodica para ejecutar revisiones en un hilo independiente.

El monitor aplica las siguientes reglas de negocio:

    1. Cancelar contratos en estado ABIERTA que no contengan
       líneas y tengan al menos un día de antigüedad.

    2. Emitir una única alerta para contratos en estado
       EN_CURSO cuya antigüedad supere el plazo establecido.

    3. Registrar el indicador de alerta para evitar
       notificaciones repetidas y permitir su persistencia.

    4. Ejecutar las revisiones periódicamente y permitir
       la detención cooperativa del hilo.

El módulo utiliza un reloj inyectable para realizar mediante
los casos de uso, la persistencia, los eventos, los reportes
y la administración del ciclo de vida del servicio.

Conceptos aplicados:
- Programación orientada a objetos.
    - Abstracción y herencia.
    - Polimorfismo mediante sobrescritura de métodos.
    - Clases anidadas.
    - Patrón de diseño Facade.
    - Concurrencia mediante threading.Thread.
    - Sincronización mediante threading.Lock.
    - Detención cooperativa de hilos.
    - Inyección de dependencias.

Referencias:
    p23_contexto3.py: Métodos especiales __enter__ y __exit__.
    jerarquia13.py: Definición y utilización de clases anidadas.
    thread07.py: Implementación de hilos mediante herencia.
    construccion09.py: Construcción e inicialización de objetos.
"""

import threading
from collections.abc import Callable
from datetime import date
from pathlib import Path
from types import TracebackType
from typing import ClassVar

from ..concurrencia.tarea import TareaPeriodica
from ..eventos.oyentes import Oyente
from ..modelo.actor import Conductor, Nivel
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
    """Coordina las operaciones principales del sistema de renta.

    Actúa como una fachada que centraliza los casos de uso
    relacionados con vehículos, conductores y contratos.

    También administra los oyentes de eventos, la
    sincronización de operaciones y el monitos periódico.

    Attributes:
        PLAZO (ClassVar[int]): Plazo de referencia para
            detectar contratos que requieren una alerta.
        catalogo (Flotilla): Catálogo de vehículos del servicio.
    """

    PLAZO: ClassVar[int] = 7
    """Días máximos que una contrato puede permanecer EN_CURSO."""

    class Monitor(TareaPeriodica):
        """Supervisa periódicamente los contratos del servicio.

        Hereda de TareaPeriodica para ejecutar revisiones
        es un hilo independiente.

        Mantiene una referencia explícita al servicio y
        registra la cantidad de revisiones ejecutadas.

        Attributes:
            _servicio (ServicioFlotilla): Servicio cuyos
                 contratos serán supervisados.
            ejecuciones (int): Cantidad de revisiones
                completadas por el monitor.
        """

        def __init__(self, servicio: "ServicioFlotilla", periodo: float) -> None:
            """Inicializa el monitor periódico de contratos.

            Configura el hilo mediante el constructor de
            TareaPeriodica, conserva la referencia al servicio
            y establece el contador inicial de revisiones.

            Args:
                servico (ServicioFlotilla): Servicio cuyos
                    contratos serán supervisados.
                periodo (float): Intervalo entre revisones,
                    expresado en segundos.

            Raises:
                ValueError: Si el periodo es menor o igual
                    a cero, según la validación de TareaPeriodica.
            """
            # TODO E12: implementar `ServicioFlotilla.Monitor.__init__`
            #raise NotImplementedError
            super().__init__(periodo=periodo, nombre="monitor")
            self._servicio = servicio
            self.ejecuciones = 0

        def ejecutar(self) -> None:
            """Realiza una revisiójn periódica de los contratos.

            Invoca el método revisar() del servicio asociado
            para comprobar cancelaciones y alertas.

            Incrementa el contador de ejecuciones cuando
            la revisión termina correctamente.
            """
            # TODO E12: implementar `ServicioFlotilla.Monitor.ejecutar`
            #raise NotImplementedError
            canceladas, alertas = self._servicio.revisar()
            self.ejecuciones += 1

            self._servicio._emitir(
                "MONITOR",
                f"Revisión automática #{self.ejecuciones}: "
                f"{canceladas} cancelaciones, "
                f"{alertas} alertas."
            )

    def __init__(
        self,
        ruta_bd: str = ":memory:",
        reloj: Callable[[], date] = date.today,
    ) -> None:
        """Inicializa el servicio de renta de vehículos.

        Configura la ubicacuón de la base de datos y almacena
        una función de reloj inyectable para obtener fechas
        durante las operaciones del sistema.

        Inicializa la colección de oyentes, el candado de
        sincronización, la referencia al monitor y el
        catálogo de vehículos.

        Args:
            ruta_bd (str): Ruta de la base de datos SQLite.
                por defecto, ":memory:" para utilizar una
                base de datos en memoria.
            reloj (Callable[[], date]): Función sin argumentos
                que devuelve la fecha actual. Por defecto,
                date.today.
        """
        self._ruta_bd = ruta_bd
        self._reloj = reloj
        self._oyentes: list[Oyente] = []
        self._candado = threading.Lock()
        self._monitor: ServicioFlotilla.Monitor | None = None
        self.catalogo = Flotilla()

    # ---------------------------------------------------------------- ciclo de vida
    def __enter__(self) -> "ServicioFlotilla":
        """Inicializa los recursos del servicio de renta.

        Abre la conexión SQLite y crea los repositorios
        necesarios para administrar vehículos, conductores
        y contrato.

        Recupera los vehículos almacenados en la base de datos
        y los incorpora al catálogo de la flotilla.

        Permite utilizar el servicio mediante un bloque with.

        Returns:
            ServicioFlotilla: Instancia actual del servicio
                con sus recursos inicializados.
        """
        # TODO E15: implementar `ServicioFlotilla.__enter__`
        #raise NotImplementedError
        self._con = abrir(self._ruta_bd)

        try:
            self._repo_vehiculos = RepositorioVehiculo(self._con)
            self._repo_conductores = RepositorioConductor(self._con)

            self._repo_contratos = RepositorioContrato(
                self._con,
                self._repo_vehiculos,
                self._repo_conductores,
            )

            self.catalogo = Flotilla(*self._repo_vehiculos.todos())
            # Recuperar las claves existentes y actualizar sus contadores.
            self._repo_conductores.todos()
            self._repo_contratos.todos()

        except Exception:
            self._con.close()
            raise

        return self

    def __exit__(
        self,
        tipo: type[BaseException] | None,
        valor: BaseException | None,
        traza: TracebackType | None,
    ) -> None:
        """Libera los recursos utilizados por el servicio.

        Se ejecuta automáticamente al finalizar un bloque with,
        tanto si las operaciones terminan correctamente como
        si ocurre una excepción.

        Detiene el monitor periódico cuando está presente
        y cierra la conexión con la base de datos SQLite.

        Args:
            tipo (type[BaseException] | None): Tipo de excepción
                producida durante la ejecución del bloque.
            valor (BaseException | None): Instancia de la
                excepción ocurrida, o None si no hubo error.
            traza (TracebackType | None): Información de la
                traza de ejecución de la excepción, o None
                cuando el bloque finaliza normalmente.
        """
        # TODO E15: implementar `ServicioFlotilla.__exit__`
        #raise NotImplementedError
        try:
            if self._monitor is not None:
                self.detener_monitor()
        finally:
            self._con.close()
    # ---------------------------------------------------------------- eventos
    def suscribir(self, oyente: Oyente) -> None:
        """Registra un oyente para recibir eventos del servicio.

        Agrega un objeto Oyente a la lista de observadores
        que serán notificados cuando ocurra un evento
        relacionado con el sistema de renta.

        Args:
            oyente (Oyente): Observador que desea recibir
                las notificaciones generadas por el servicio.
        """
        # TODO E15: implementar `ServicioFlotilla.suscribir`
        #raise NotImplementedError
        self._oyentes.append(oyente)

    def _emitir(self, evento: str, detalle: str) -> None:
        """Notifica un evento a todos los oyentes registrados.

        Recorre la colección de observadores del servicio
        e invaca el método notificar() de cada uno.

        Permite comunicar acontecimientos del sistema
        sin depender de las clases concretas de los oyentes.

        Args:
            evento (str): Nombre del acontecimiento ocurrido.
            detalle (str): Información asociada al evento.
        """
        # TODO E15: implementar `ServicioFlotilla._emitir`
        #raise NotImplementedError
        for oyente in tuple(self._oyentes):
            oyente.notificar(evento, detalle)
    # ---------------------------------------------------------------- casos de uso
    def registrar_vehiculo(self, vehiculo: Vehiculo) -> None:
        """Registra un vehículo en la base de datos y la flotilla.

        Alamacena el vehículo mediante su repositorio SQLite
        y lo incorpora al catálogo de vehículos del servicio.

        Utiliza un candado para sincronizar las operaciones
        de registro y emite un evento de alta al finalizar.

        Args:
            vehiculo (Vehiculo): Vehículo que se desea registrar.

        Raises:
            ValueError: Si la clave del vehículo ya está registrada
            en el catálogo.
        """
        # TODO E15: implementar `ServicioFlotilla.registrar_vehiculo`
        #raise NotImplementedError
        with self._candado:
            if any(
                actual.clave == vehiculo.clave
                for actual in self.catalogo.todos()
            ):
                raise ValueError("El vehículo ya está registrado")

            self._repo_vehiculos.guardar(vehiculo)
            self.catalogo.agregar(vehiculo)

        self._emitir("ALTA", vehiculo.clave)

    def registrar_conductor(self, conductor: Conductor) -> None:
        """Registra un conductor en la base de datos SQLite.

        Guarda o actualiza la información del conductor
        mediante su repositorio especializado.

        Sincroniza el acceso al repositorio y emite un evento
        de alta después de completar el registro.

        Args:
            conductor (Conductor): Conductor que se desea
                registrar o actualizar en la base de datos.
        """
        # TODO E15: implementar `ServicioFlotilla.registrar_conductor`
        #raise NotImplementedError
        with self._candado:
            self._repo_conductores.guardar(conductor)

        self._emitir("ALTA", conductor.clave)

    def editar_vehiculo(
            self,
            clave: str,
            nombre: str,
            precio: float,
            valor: int
    ) -> None:
        """Actualiza un vehículo conservando su clave original."""
        with self._candado:
            anterior = self.catalogo.obtener(clave)

            if self._repo_vehiculos.tiene_contratos(clave):
                raise ValueError(
                    "El vehículo tiene contratos asociados."
                )

            nuevo = Vehiculo.crear(
                anterior.tipo,
                nombre,
                precio,
                valor,
                clave
            )

            self._repo_vehiculos.guardar(nuevo)
            self.catalogo.quitar(clave)
            self.catalogo.agregar(nuevo)

        self._emitir(
            "EDICION",
            f"Vehículo {clave}: "
            f"{anterior.nombre} -> {nuevo.nombre}; "
            f"tarifa {anterior.precio_base:.2f} -> "
            f"{nuevo.precio_base:.2f} MXN; "
            f"especificación {anterior.valor_atributo()} -> "
            f"{nuevo.valor_atributo()}."
        )

    def eliminar_vehiculo(self, clave: str) -> None:
        """Elimina un vehículo sin contratos asociados."""
        with self._candado:
            vehiculo = self.catalogo.obtener(clave)

            if self._repo_vehiculos.tiene_contratos(clave):
                raise ValueError(
                    "No se puede eliminar un vehículo "
                    "asociado a un contrato."
                )

            self._repo_vehiculos.eliminar(clave)
            self.catalogo.quitar(clave)

        self._emitir(
            "BAJA",
            f"Vehículo eliminado: {clave} - {vehiculo.nombre}."
        )

    def editar_conductor(
            self,
            clave: str,
            nombre: str,
            correo: str,
            nivel: str
    ) -> None:
        """Actualiza los datos de un conductor registrado."""
        with self._candado:
            anterior = self._repo_conductores.obtener(clave)

            if anterior is None:
                raise ValueError("Conductor no encontrado")

            if self._repo_conductores.tiene_contratos(clave):
                raise ValueError(
                    "El conductor tiene contratos asociados."
                )

            nuevo = Conductor(
                nombre,
                correo,
                Nivel.desde_nombre(nivel),
                clave
            )

            self._repo_conductores.guardar(nuevo)

        self._emitir(
            "EDICION",
            f"Conductor {clave}: "
            f"{anterior.nombre} -> {nuevo.nombre}; "
            f"nivel {anterior.nivel} -> {nuevo.nivel}; "
            "correo actualizado."
        )

    def eliminar_conductor(self, clave: str) -> None:
        """Elimina un conductor sin contratos asociados."""
        with self._candado:
            conductor = self._repo_conductores.obtener(clave)

            if conductor is None:
                raise ValueError("Conductor no encontrado")

            if self._repo_conductores.tiene_contratos(clave):
                raise ValueError(
                    "No se puede eliminar un conductor "
                    "asociado a un contrato."
                )

            self._repo_conductores.eliminar(clave)

        self._emitir(
            "BAJA",
            f"Conductor eliminado: {clave} - {conductor.nombre}."
        )

    def conductores(self) -> list[Conductor]:
        """Recupera todos los conductores registrados en SQLite.

        Consulta los registros mediante RepositorioConductor
        y devuelve los objetos recontruidos desde la base
        de datos.

        Utiliza el candado del servicio para sincronizar
        el acceso con otras operaciones protegidas.

        Returns:
            list[Conductor]: Conductores almacendados
                en la base de datos. Devuelve una lista
                vacía cuando no exite registros.
        """
        # TODO E15: implementar `ServicioFlotilla.conductores`
        #raise NotImplementedError
        with self._candado:
            return self._repo_conductores.todos()

    def abrir(self, clave_conductor: str) -> Contrato:
        """Abre una contrato de renta para un conductor registrado.

        Busca al conductor mediante su repositorio y crea
        un contrato en estado ABIERTA utilizando la fecha
        proporcionada por el reloj inyectado.

        Guarda el contrato en SQLite y emite un evento
        de alta después de completar la operación.

        Args:
            clave_conductor (str): Clave del conductor
                que solicita la apertura del contrato.

        Returns:
            Contrato: Contrato y almacenado en SQLite.

        Raises:
            KeyError: Si el conductor no está registrado.
        """
        # TODO E15: implementar `ServicioFlotilla.abrir`
        #raise NotImplementedError
        with self._candado:
            conductor = self._repo_conductores.obtener(clave_conductor)

            if conductor is None:
                raise KeyError("Conductor no encontrado")

            contrato = Contrato(
                conductor=conductor,
                fecha=self._reloj(),
            )

            self._repo_contratos.guardar(contrato)

        self._emitir("ALTA", contrato.clave)
        return contrato

    def agregar_linea(self, clave_contrato: str, clave_vehiculo: str, dias: int) -> Contrato:
        """Agrega una línea de renta a un contrato existente.

        Recupera el contrato y el vehículo indicados,
        agrega una línea mediante el método Contrato.agregar()
        y guarda los cambios en SQLite.

        Utiliza el candado del servicio para sincronizar
        las operaciones.

        Args:
            clave_contrato (str): Identificador del contrato.
            clave_vehiculo (str): Identificador del vehículo.
            dias (int): Cantidad de días de renta.

        Returns:
            Contrato: Contrato actualizado con la nueva línea.

        Raises:
            KeyError: Si el contrato o vehículo no existe.
            ValueError: Si el contrato no está abierto o
                la cantidad de días es inválida.
        """
        # TODO E15: implementar `ServicioFlotilla.agregar_linea`
        #raise NotImplementedError
        with self._candado:
            contrato = self._requerir(clave_contrato)
            vehiculo = self.catalogo.obtener(clave_vehiculo)

            contrato.agregar(vehiculo, dias)
            self._repo_contratos.guardar(contrato)

        return contrato

    def cambiar_estado(self, clave_contrato: str, nuevo: str) -> Contrato:
        """Cambia el estado de un contrato registrado.

        Recupera el contrato y solicita la transición
        mediante el método Contrato.cambiar_estado().

        Guarda el actualizado en SQLite y emite
        un evento para notificar la modificación.

        Args:
            clave_contrato (str): Identificador del contrato.
            nuevo (str): Nuevo estado solicitado.

        Returns:
            Contrato: Contrato con el estado actualizado.

        Raises:
            KeyError: Si el contrato no existe.
            ValueError: Si la transición no está permitida.
        """
        # TODO E15: implementar `ServicioFlotilla.cambiar_estado`
        #raise NotImplementedError
        with self._candado:
            contrato = self._requerir(clave_contrato)

            contrato.cambiar_estado(nuevo)
            self._repo_contratos.guardar(contrato)

        self._emitir("ESTADO", f"{contrato.clave}:{nuevo}")
        return contrato

    def contratos(self, estado: str | None = None) -> list[Contrato]:
        """Recupera todos los contratos o filtra ppor estado.

        Consulta los contratos almacenados mediante
        RepositorioContrato y permite seleccionar
        únicamente aquellos cuyo estado coincida
        con el valor proporcionado.

        Args:
            estado (str | None): Estado utilizado para filtrar.
                Si es  None, se recuperan todos los contratos.

        Returns:
            list[Contrato]: Contratos encontrados.
                Devuelve una lista vacía si no hay coincidencias.
        """
        # TODO E15: implementar `ServicioFlotilla.contratos`
        #raise NotImplementedError
        with self._candado:
            encontrados = self._repo_contratos.todos()

        if estado is None:
            return encontrados

        return [
            contrato
            for contrato in encontrados
            if contrato.estado == estado
        ]

    def _requerir(self, clave: str) -> Contrato:
        """Recupera un contrato existente mediante su clave.

        Consulta el repositorio de contratos y comprueba
        que exista un registro con el identificador indicado.

        Args:
            clave(str): Identificador del contrato solicitado.

        Returns:
            Contrato: Contrato recuperado de SQLite.

        Raises:
            KeyError: Si no existe un contrato con esa clave.
        """
        # TODO E15: implementar `ServicioFlotilla._requerir`
        #raise NotImplementedError
        contrato = self._repo_contratos.obtener(clave)

        if contrato is None:
            raise KeyError(f"Contrato no encontrado: {clave}")

        return contrato
    # ---------------------------------------------------------------- monitor
    def revisar(self) -> tuple[int, int]:
        """Revisa los contratos y aplica las reglas del monitor.

        Cancela los contratos ABIERTA que no contienen líneas
        y tienen al menos un día de antigüedad.

        Emite una alerta única para contratos EN_CURSO cuya
        antigüedad supera el plazo establecido y que todavía
        no han sido alertados.

        Persiste los cambios en SQLite y notifica los eventos
        correspondientes a los oyentes registrados.

        Returns:
            tuple[int, int]: Tupla con la cantidad de contratos
                cancelados y de alertas emitidas, respectivamente.
        """
        # TODO E12: implementar `ServicioFlotilla.revisar`
        #raise NotImplementedError
        canceladas = 0
        alertas = 0
        eventos: list[tuple[str, str]] = []
        hoy = self._reloj()

        with self._candado:
            contratos = self._repo_contratos.todos()

            for contrato in contratos:
                antiguedad = contrato.antiguedad(hoy)

                if(
                    contrato.estado == Contrato.ABIERTA
                    and not contrato.lineas
                    and antiguedad >= 1
                ):
                    contrato.cambiar_estado(Contrato.CANCELADA)
                    self._repo_contratos.guardar(contrato)

                    canceladas += 1
                    eventos.append(("CANCELACION", contrato.clave))


                elif (
                        contrato.estado == Contrato.EN_CURSO
                        and antiguedad > self.PLAZO
                        and not contrato._alertada
                ):
                    contrato._alertada = True
                    self._repo_contratos.guardar(contrato)

                    alertas += 1
                    eventos.append(("ALERTA", contrato.clave))

        for evento, detalle in eventos:
            self._emitir(evento, detalle)

        return canceladas, alertas


    def iniciar_monitor(self, periodo: float = 60.0) -> None:
        """Inicia la supervisión periódica de los contratos.

        Crea un monitor asociado al servicio y lo ejecuta
        en el hilo independiente.

        Evita iniciar un segundo monitor si ya existe
        uno que se encuentra activo.

        Args:
            periodo (float): Intervalo en segundos entre
                las revisiones. Por defecto, 60.0.

        Raises:
            ValueError: Si el periodo es menor o igual a cero.
        """
        # TODO E12: implementar `ServicioFlotilla.iniciar_monitor`
        #raise NotImplementedError
        with self._candado:
            if self._monitor is not None and self._monitor.is_alive():
                return

            self._monitor = ServicioFlotilla.Monitor(self, periodo)
            self._monitor.start()

    def detener_monitor(self) -> None:
        """Solicita la detención del monitor de contratos.

        Utiliza el mecanismo de detención cooperativa
        heredado de TareaPeriodica para finalizar el hilo.

        Si el monitor termina correctamente, elimina
        la referencia al monitor activo.
        """
        # TODO E12: implementar `ServicioFlotilla.detener_monitor`
        #raise NotImplementedError
        monitor = self._monitor

        if monitor is None:
            return

        monitor.detener()

        if not monitor.is_alive():
            self._monitor = None

    @property
    def monitor(self) -> "ServicioFlotilla.Monitor | None":
        """Devuelve el monitor asociado al servicio.

        Permite consultar el objeto encargado de realizar
        las revisiones periódicas de contratos.

        Returns:
            ServicioFlotilla.Monitor | None: Monitor asociado
                al servicio, o None si no hay uno disponible.
        """
        return self._monitor

    # ---------------------------------------------------------------- respaldo
    def respaldar(self, ruta: str | Path) -> int:
        """Genera un respaldo de los contratos del servicio.

        Recupera todos los contratos almacenados en SQLite
        y delega su serialización a la función respaldar()
        del módulo de persistencia.

        Protege la consulta y generación del respaldo
        mediante el candado del servicio.

        Args:
            ruta (str | Path): Ubicación del archivo donde
                se guardará el respaldo de contratos.

        Returns:
            int: Cantidad de contratos incluidos
                en el archivo de respaldo.
        """
        # TODO E14: implementar `ServicioFlotilla.respaldar`
        #raise NotImplementedError
        with self._candado:
            contratos = self._repo_contratos.todos()
            return respaldo.respaldar(ruta, contratos)

    # ---------------------------------------------------------------- reportes
    def conteo_por_estado(self) -> dict[str, int]:
        """Cuenta los contratos registrados según su estado.

        Consulta los contratos almacenados en SQLitw y
        clasifica cada uno de acuerdo con su estado actual.

        Incluye siempre los cuatro estados definidos
        por Contrato, incluso cuando su conteo es cero.

        Returns:
            dict[str, int]: Diccionario que relaciona cada
                estado con su cantidad de contratos.
        """
        # TODO E16: implementar `ServicioFlotilla.conteo_por_estado`
        #raise NotImplementedError
        with self._candado:
            contratos = self._repo_contratos.todos()

        conteo = {
            Contrato.ABIERTA: 0,
            Contrato.EN_CURSO: 0,
            Contrato.CERRADA: 0,
            Contrato.CANCELADA: 0,
        }

        for contrato in contratos:
            conteo[contrato.estado] += 1

        return conteo

    def ingresos_por_tipo(self) -> dict[str, float]:
        """Calculalos ingresos de contratos cerrados por tipo de vehículo.

        Recupera los contratos almacenados en SQLite y procesa
        únicamente aquellos cuyo estado es CERRADA.

        Acumula los importes de sus líneas según el tipo de
        vehículo y aplica el descuento del conductor.

        Los importes finales se redondean a dos decimales.

        Returns:
            dict[str, float]: Diccionario que relaciona cada tipo
                de vehículo con el ingreso total correspondiente.
                Los  tipos sin Ingresos no se incluyen.
        """
        # TODO E16: implementar `ServicioFlotilla.ingresos_por_tipo`
        #raise NotImplementedError
        with self._candado:
            contratos = self._repo_contratos.todos()

        ingresos: dict[str, float] = {}

        for contrato in contratos:
            if contrato.estado != Contrato.CERRADA:
                continue

            descuento = contrato.conductor.descuento()

            for linea in contrato.lineas:
                tipo = linea.vehiculo.tipo
                importe = linea.importe() * (1 - descuento)

                ingresos[tipo] = ingresos.get(tipo, 0.0) + importe

        return {
            tipo: round(importe, 2)
            for tipo, importe in ingresos.items()
        }

    def top_vehiculos(self, n: int = 3) -> list[tuple[str, int]]:
        """Obtiene los vehículos con más días acumulados de renta.

        Recorre las líneas de todos los contratos alamacenados
        y suma los días correspondientes a cada vehículo.

        Ordena los resultados de mayor a menor cantidad de días.
        En caso de empate, utiliza la clave del vehículo como
        criterio secundario de ordenamiento.

        Args:
            list[tuple[str, int]]: Lista de tuplas con la clave
                del vehículo y sus días acumulados.
                Devuelve una lista vacía si no hay registros
                o si n es menor o igual a cero.
        """
        # TODO E16: implementar `ServicioFlotilla.top_vehiculos`
        #raise NotImplementedError
        with self._candado:
            contratos = self._repo_contratos.todos()

        dias: dict[str, int] = {}

        for contrato in contratos:
            for linea in contrato.lineas:
                clave = linea.vehiculo.clave

                dias[clave] = dias.get(clave, 0) + linea.dias

        ordenados = sorted(
            dias.items(),
            key=lambda par: (-par[1], par[0]),
        )

        return ordenados[:max(n, 0)]

    def ticket_promedio(self) -> float:
        """Calcula el importe promedio de los contrsto cerrados.

        Consulta los contratos registrados en SQLite
        y selecciona únicamente aquellos cuyo estado
        es CERRADA.

        Suma los imports finales mediante Contrato.total()
        y divide el resultado entre la cantidad de
        contratos cerrados.

        Returns:
            float: Importe promedio de los contratos cerrados,
            redondeado a dos decimales. Devuelve 0.0
            cuando no existen contratos cerrados.
        """
        # TODO E16: implementar `ServicioFlotilla.ticket_promedio`
        #raise NotImplementedError
        with self._candado:
            contratos = self._repo_contratos.todos()

        cerrados = [
            contrato
            for contrato in contratos
            if contrato.estado == Contrato.CERRADA
        ]

        if not cerrados:
            return 0.0

        suma = sum(contrato.total() for contrato in cerrados)

        return round(suma / len(cerrados), 2)
