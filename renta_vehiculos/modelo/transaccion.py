"""Gestiona los contratos de renta y sus líneas de vehículos.

E07 implementa el contrato, sus estados, las transiciones
permitidas y la composición con sus líneas de renta.

E08 calcula los importes, descuentos y totales del copntrato.

E014 incorpora los mecanismos necesarios para la
serialización y restaurantes de contratos.

Referencias:
    demo.py y jerarquias13.py: Clases anidadas.
    contruccion13.py: Relación de composición.
    thrad07.py: Secciones críticas y sincronización.
    persistencia03.py: Serialización de objetos con pickle.
"""

import threading
from datetime import date
from typing import ClassVar

from .actor import Conductor
from .clave import Clave
from .contrato import Tarifable
from .elemento import Vehiculo


class Contrato:
    """Representa un contrato de renta de vehículos.

    Administra la identidad del contrato, su conductor,
    fecha, estado y líneas de renta.

    Controla las transiciones permitidas entre estados.
    y mantiene una relación de composición con sus líneas.

    Attributes:
        PREFIJO (ClassVar[str]): Prefijo CTR para las claves.
        ABIERTA (ClassVar[str]): Estado inicial del contrato.
        EN_CURSO (ClassVar[str]): Contrato de renta iniciado.
        CERRADA (ClassVar[str]): Contrato finalizado.
        CANCELADA (ClassVar[str]): Contrato cancelado.
        TRANSICIONES (ClassVar[dict[str, tuple[str, ....]]]):
            Estados a los que se permite cambiar desde cada estado.
    """

    PREFIJO: ClassVar[str] = "CTR"
    ABIERTA: ClassVar[str] = "ABIERTA"
    EN_CURSO: ClassVar[str] = "EN_CURSO"
    CERRADA: ClassVar[str] = "CERRADA"
    CANCELADA: ClassVar[str] = "CANCELADA"
    # TODO E07: traducir el diagrama de estados (§6) a una tabla de transiciones
    TRANSICIONES: ClassVar[dict[str, tuple[str, ...]]] = {
        ABIERTA: (EN_CURSO, CANCELADA),
        EN_CURSO: (CERRADA, CANCELADA),
        CERRADA: (),
        CANCELADA: (),
    }

    class Linea:
        """Representa una línea de renta perteneciente a un contrato.

        Forma parte de la composición del contrato y mantiene
        una referencia explícita a su objeto contenedor.

        Attributes:
            contenedora (Contrato): Contrato al que pertenece la línea.
            vehiculo (Vehiculo): Vehículo asociao a la renta.
            dias (in): Cantidad de días de renta, mayor o igual a uno.
        """

        def __init__(self, contenedora: "Contrato", vehiculo: Vehiculo, dias: int) -> None:
            """Inicializa un línea de renta asociada a un contrato.

            Recibe el contrato contenedor, el vehículo y la cantidad
            de días de renta. Valida la duración antes de almacenarla.

            Args:
                contenedora (Contrato): Contrato propietario de la línea.
                vehiculo (Vehiculo): Vehículo incluido en la renta.
                dias (int): Cantidad de días, mayor o igual a uno.

            Raises:
                ValueError: Si los días no son un entero válido
                    o son menores que uno.
            """
            # TODO E07: implementar `Contrato.Linea.__init__`
            #raise NotImplementedError
            if isinstance(dias, bool) or not isinstance(dias, int) or dias  < 1:
                raise ValueError("Los días deben ser un entero mayor o igual a 1")

            self._contenedora = contenedora
            self._vehiculo = vehiculo
            self._dias = dias

        @property
        def contenedora(self) -> "Contrato":
            """Devuelve el contrato al que pertenece la línea.

            Mantiene una referencia explícita al objeto contenedor
            entro de la relación de composición.

            Returns:
                Contrato: Contrato propietario de la línea.
            """
            # TODO E07: implementar `Contrato.Linea.contenedora`
            #raise NotImplementedError
            return self._contenedora

        @property
        def vehiculo(self) -> Vehiculo:
            """Devuelve el vehículo asociado a la línea de renta.

            Returns:
                Vehiculo: Objeto vehículo registrado en la línea.
            """
            # TODO E07: implementar `Contrato.Linea.vehiculo`
            #raise NotImplementedError
            return self._vehiculo

        @property
        def dias(self) -> int:
            """Devuelve la cantidad de días de renta de la línea.

            Returns:
                int: Número de días de renta, mayor o igual a uno.
            """
            # TODO E07: implementar `Contrato.Linea.dias`
            #raise NotImplementedError
            return self._dias

        def importe(self) -> float:
            """Calcula el importe correspondiente a la línea de renta.

            Delega el cálculo en el método cotizar() del vehículo,
            utilizando la cantidad de días registrada en la línea.
            La cotización aplica el comportamiento polimórfico
            del tipo de vehículo.

            Returns:
                float: Importe de la línea redondeado a dos decimales.
            """
            # TODO E08: implementar `Contrato.Linea.importe`
            #raise NotImplementedError
            return self.vehiculo.cotizar(self.dias)

    def __init__(
        self,
        conductor: Conductor,
        fecha: date,
        clave: str | None = None,
        estado: str = "ABIERTA",
        alertada: bool = False,
    ) -> None:
        """Inicializa un contrato de renta de vehículos.

        Asocis un conductor y una fecha al contrato, establece
        su identidad y estado, e inicializa la colección de líneas.

        También prepara un canddado para proteger operaciones
        concurrentes y conserva el indicador de alerta.

        Args:
            conductor (Conductor): Conductor responsable de la renta.
            fecha (date): Fecha de apertura del contrato.
            clave (str | None): Identificador del contrato.
                Si es None, se genera automáticamente.
            estado (str): Estado inicial si ya se emtió una alerta.
                por omisión, False.

            Raises:
                ValueError: Si la clave proporcionada es inválida
                    o el estado no está reconocido.
            """
        # TODO E07: implementar `Contrato.__init__`
        #raise NotImplementedError
        self._conductor = conductor
        self._fecha = fecha

        if clave is None:
            self.__clave = Clave.siguiente(self.PREFIJO)
        else:
            if not Clave.es_valida(clave) or clave[:3] != self.PREFIJO:
                raise ValueError("Clave de contrato inválida")

            Clave.registrar(clave)
            self.__clave = clave

        if estado not in self.TRANSICIONES:
            raise ValueError("Estado de contrato desconocido")

        self._estado = estado
        self._lineas: list[Contrato.Linea] = []
        self._alertada = alertada
        self._candado = threading.Lock()


    @property
    def clave(self) -> str:
        """Devuelve la clave asignada al contrato.

        Permite consultar el identificador del contrato
        mediante una propiedad de solo lectura.

        Returns:
            str: Identificador del contrato con formato CTR-0000.
        """
        # TODO E07: implementar `Contrato.clave`
        #raise NotImplementedError
        return self.__clave

    @property
    def conductor(self) -> Conductor:
        """Devuelve el conductor responsable del contrato.

        Returns:
            Conductor: Objeto conductor asociado a la renta.
        """
        # TODO E07: implementar `Contrato.conductor`
        #raise NotImplementedError
        return self._conductor

    @property
    def fecha(self) -> date:
        """Devuelve la fecha de apertura del contrato.

        Returns:
            date: Fecha registrada al crear el contrato.
        """
        # TODO E07: implementar `Contrato.fecha`
        #raise NotImplementedError
        return self._fecha

    @property
    def estado(self) -> str:
        """Devuelve el estado actual del contrato.

        Returns:
            str: Estado registrado del contrato, que puede ser
                ABIERTA, EN_CURSO O CANCELADA.
        """
        # TODO E07: implementar `Contrato.estado`
        #raise NotImplementedError
        return self._estado

    @property
    def lineas(self) -> tuple["Contrato.Linea", ...]:
        """Devuelve una vista inmutable de las l{ineas del contrato.

        Crea una tupla a partir de la colecci{on interna,
        evitando que se modifique directamente su estructura.

        Returns:
            tuple[Contrato.Linea, ...]: Tupla con las líneas
                registradas en el contrato.
        """
        # TODO E07: implementar `Contrato.lineas`
        #raise NotImplementedError
        with self._candado:
            return tuple(self._lineas)

    def agregar(self, vehiculo: Vehiculo, dias: int) -> "Contrato.Linea":
        """Agrega una nueva l{inea de renta al contrato.

        Comprueba que el contrato esté abierto y crea unalínea
        asociada al propio contrato. Protege la operación mediante
        un candado para evitar modificaciones concurrente.

        Args:
            vehiculo (Vehiculo): Vehículo que se desea rentar.
            dias (int): Número de días de renta, mayor o igual a uno.

        Returns:
            Contrato.Linea: Línea creada y agregada al contrato.

        Raises:
            ValueError: Si el contrato no está abierto o
                la cantidad de días es inválida.
        """
        # TODO E07: implementar `Contrato.agregar`
        #raise NotImplementedError
        with self._candado:
            if self._estado != self.ABIERTA:
                raise ValueError("Solo se pueden agregar líneas a contratos abiertos")

            linea = Contrato.Linea(self, vehiculo, dias)
            self._lineas.append(linea)

            return linea

    def _restaurar_linea(self, vehiculo: Vehiculo, dias: int) -> None:
        """Restaura una línea de renta sin comprobar el estado.

        Se utiliza internamente durante la recuperación de datos
        persistidos. Crea una línea asociada al contrato y la agrega
        a su colección, aunque el contrato no está abierto.

        Args:
            vehiculo (Vehiculo): Vehículo asociado a la línea restaurada.
            dias (int): Cantidad de días registrados en la renta.

        Raises: ValueError: Si la cantidad de días es inválida.
        """
        # TODO E07: implementar `Contrato._restaurar_linea`
        #raise NotImplementedError
        with self._candado:
            linea = Contrato.Linea(self, vehiculo, dias)
            self._lineas.append(linea)

    def cambiar_estado(self, nuevo: str) -> None:
        """Aplica una transición válida de TRANSICIONES.

        Raises:
            ValueError: transición no permitida o EN_CURSO sin líneas.
        """
        # TODO E07: implementar `Contrato.cambiar_estado`
        #raise NotImplementedError
        with self._candado:
            if nuevo not in self.TRANSICIONES[self._estado]:
                raise ValueError("Transición de estado no permitida")

            if nuevo == self.EN_CURSO and not self._lineas:
                raise ValueError("Nose puede iniciar un contrato sin líneas")

            self._estado = nuevo

    def antiguedad(self, hoy: date) -> int:
        """Calcula los días transcurridos desde la apertura del contrato.

        Obtiene la diferencia entre la fecha proporcionada y
        la fecha de apertura registrada en el contrato.

        Args:
            hoy (date): Fecha utilizada para calcular la antigüedad.

        Returns:
            int: Diferencia en días entre ambas fechas.
        """
        # TODO E07: implementar `Contrato.antiguedad`
        #raise NotImplementedError
        return (hoy - self.fecha).days

    def subtotal(self) -> float:
        """Calcula el subtotal de las líneas del contrato.

        Suma los importes obtenidos mediante el método importe()
        de cada línea y redondea el resultado a dos decimales.

        Returns:
            float: Subtotal del contrato antes de aplicar
                el descuento del conductor.
        """
        # TODO E08: implementar `Contrato.subtotal`
        #raise NotImplementedError
        suma = sum((linea.importe() for linea in self.lineas), 0.0)

        return Tarifable.redondear(suma)

    def descuento(self) -> float:
        """Calcula el importe descontado del subtotal del contrato.

        Obtiene el porcentaje correspondiente al nivel del
        conductor y lo aplica sobre el subtotal de la renta.

        Returns:
            float: Cantidad monetaria descontada del contrato,
                redondeada a dos decimales.
        """
        # TODO E08: implementar `Contrato.descuento`
        #raise NotImplementedError
        porcentaje = self.conductor.descuento()

        monto = self.subtotal() * porcentaje

        return Tarifable.redondear(monto)

    def total(self) -> float:
        """Calcula el importe final que debe pagar el conductor.

        Resta del subtotal el descuento correspondiente
        al nivel del conductor.

        Returns:
            float: Total del contrato despúes de aplicar
                el descuento, redondeado a dos decimales.
        """
        # TODO E08: implementar `Contrato.total`
        #raise NotImplementedError
        importe_final = self.subtotal() - self.descuento()

        return Tarifable.redondear(importe_final)

    def __getstate__(self) -> dict[str, object]:
        """Prepara el estado el contrato para su serialización.

        Obtiene una copia de los atributos del contrato y
        excluye el candado de sincronización, porque los
        objetos threading.Lock no puede serializarse
        mediante pickle.

        Returns:
            dict[str, object]: Diccionario con los atributos
                serializables del contrato.
        """
        # TODO E14: implementar `Contrato.__getstate__`
        #raise NotImplementedError
        estado = self.__dict__.copy()
        estado.pop("_candado", None)
        return estado

    def __setstate__(self, estado: dict[str, object]) -> None:
        """Restaura el estado de un contrato deserializado.

        Recupera los atributos almacenados durante la
        serialización y crea un nuevo candado para permitir
        operaciones concurrentes sobre el contrato.

        Args:
            estado (dict[str, object]): Diccionario con los
                atributos recuperados del respaldo.
        """
        # TODO E14: implementar `Contrato.__setstate__`
        #raise NotImplementedError
        self.__dict__.update(estado)
        self._candado = threading.Lock()

    def __str__(self) -> str:
        """Devuelve una representación textual del contrato.

        Incluye la clave, el conductor responsable, la fecha,
        el estado actual y la cantidad de líneas de renta.

        Permite mostrar información descriptiva del contrato
        mediante las funciones print() y str().

        Returns:
            str: Cadena con la información general del contrato.
        """
        # TODO E07: implementar `Contrato.__str__`
        #raise NotImplementedError
        return (
            f"Contrato: {self.clave} | "
            f"Conductor: {self.conductor.nombre} | "
            f"Fecha: {self.fecha.isoformat()} | "
            f"Estado: {self.estado} | "
            f"Líneas: {len(self.lineas)}"
        )
