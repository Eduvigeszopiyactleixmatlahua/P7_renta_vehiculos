"""E04–E05. Clase base abstracta, capacidades (mixins) y subtipos.

Referencias: jerarquia05.py (especialización), jerarquia06.py (ABC),
jerarquia11.py y jerarquia12.py (herencia múltiple y colisión de métodos),
encapsulacion03.py (propiedad calculada), persona03.py (name mangling),
p10_match.py (``match``).
"""

from abc import abstractmethod
from typing import ClassVar

from .clave import Clave
from .contrato import Tarifable


class Vehiculo(Tarifable):
    """Abstracción central: vehículo de la flotilla."""

    PREFIJO: ClassVar[str] = ""

    def __init__(self, nombre: str, precio_base: float, clave: str | None = None) -> None:
        """Inicializa los atributos conumes de un vehículo.
        Args:
            nombre (str): Nombre descriptivo del vehículo.
            precio_base (float): Precio de renta por día, mayor que cero
            clave (str | None): Clave existente del vehículo.
                Si es None, se genera una nueva clave.
        Raises:
            ValueError: Si el nombre está vacío, el precio no es
            positivo o la clave es inválida.
        """
        # TODO E04: implementar `Vehiculo.__init__`
        #raise NotImplementedError
        self.nombre = nombre
        self.precio_base = precio_base

        if clave is None:
            self.__clave = Clave.siguiente(self.PREFIJO)
        else:
            if (not Clave.es_valida(clave)
                or clave[:3] != self.PREFIJO):
                raise ValueError("La clave no corresponde al tipo de vehículo")

            Clave.registrar(clave)
            self.__clave = clave


    @property
    def clave(self) -> str:
        """Devuelve la clave única que identifica al vehículo.

        Returns:
            str: Clave del vehículo en formato PPP-0000.
        """
        # TODO E04: implementar `Vehiculo.clave`
        #raise NotImplementedError
        return self.__clave

    @property
    def nombre(self) -> str:
        """Devuelve el nombre descriptivo del vehículo.

        Returns:
            str: Nombre del vehículo almacenado en la instancia.
        """
        # TODO E04: implementar `Vehiculo.nombre`
        #raise NotImplementedError
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        """Asigna el nombre del vehículo después de validarlo.

        Args:
            valor (str): Nombre que se desea asignar al vehículo.
        Raises:
            ValueError: Si el nombre está vacío o contiene solo espacios.
        """
        # TODO E04: implementar `Vehiculo.nombre`
        #raise NotImplementedError
        nombre_limpio = valor.strip()

        if not nombre_limpio:
            raise ValueError("El nombre no puede estar vacío")
        self._nombre = nombre_limpio

    @property
    def precio_base(self) -> float:
        """Devuelve el precio base diario de renta del vehículo.

        Returns:
            float: Precio de renta por día, mayor que cero.
        """
        # TODO E04: implementar `Vehiculo.precio_base`
        #raise NotImplementedError
        return self._precio_base

    @precio_base.setter
    def precio_base(self, valor: float) -> None:
        """Asigna el precio base diario del vehículo después de validarlo.

        Args:
            valor (float): Precio diario que se desea asignar,
            mayor que cero.
        Raises:
            ValueError: Si el precio base es menor o igual a cero.
        """
        # TODO E04: implementar `Vehiculo.precio_base`
        #raise NotImplementedError
        if valor  <= 0:
            raise ValueError("El precio base debe ser mayor que cero")
        self._precio_base = float(valor)

    @property
    def tipo(self) -> str:
        """Devuelve el prefijo que identifica el tipo de vehículo.

        Returns:
            str: Prefijo correspondiente al subtipo del vehículo.
        """
        return self.PREFIJO

    def recargo(self) -> float:
        """Devuelve el recargo aplicable por las capacidades del vehículo.

        Returns:
            float: Recargo expresado como proporción decimal.
                En la clase base es 0.0.
        """
        return 0.0

    @abstractmethod
    def factor(self) -> float:
        """Define el factor multiplicativo de la tarifca del vehículo.

        Returns:
            float: Factor calculado según las características
                específicas del subtipo de vehículo.
        """

    @abstractmethod
    def valor_atributo(self) -> int:
        """Devuelve el valor del atributo cartacterístico del vehículo.

        Returns:
            int: Valor del atributo específico del subtipo,
                utilizando para su persistencia.
        """

    def _calcular(self, dias: int) -> float:
        """Calcula el importe de renta según las características del vehículo.

        Multiplica el precio base por los días de renta, aplica el
        factor del subtipo y los recargos de las capacidades.

        Args:
            dias (int): Número de días de renta, mayor o igual a 1.

        Returns:
            float: Importe calculado antes del redondeo final.
        """
        # TODO E04: implementar `Vehiculo._calcular`
        #raise NotImplementedError
        subtotal = self.precio_base * dias
        importe_factor = subtotal * self.factor()
        total = importe_factor * (1 + self.recargo())

        return total

    def copiar(self) -> "Vehiculo":
        """Crea una copia del vehículo con una nueva identidad.

        Conserva el tipo, nombre, precio base y atributo
        característico, pero genera una clave diferente.

        Returns:
            Vehiculo: Nueva instancia del mismo subtipo
                con una clave distinta a la original.
        """
        # TODO E05: implementar `Vehiculo.copiar`
        #raise NotImplementedError
        return Vehiculo.crear(
            self.tipo,
            self.nombre,
            self.precio_base,
            self.valor_atributo()
        )

    @staticmethod
    def crear(
        prefijo: str, nombre: str, precio_base: float, valor: int, clave: str | None = None
    ) -> "Vehiculo":
        """Crea un vehículo del subtipo correspondiente según su prefijo.

        Args:
            prefijo (str): Código que identifica el tipo de vehículo.
            nombre (str): Nombre descriptivo del vehículo.
            precio_base (float): Precio de renta por día, mayor que cero.
            valor (int): Atributo característico del subtipo:
                cilindrada, plazas o capacidad de carga.
            clave (str | None): Clave existente deñ vehículo.
                Si es None, se genera una nueva clave.
        Returns:
            Vehiculo: Nueva instancia de Compacto, Suv o Van
                según el prefijo proporcionado.
        Raises:
            ValueError: si el prefijo es desconocido o los datos
                del vehículo no cumplen las validaciones.
        """
        # TODO E05: implementar `Vehiculo.crear`
        #raise NotImplementedError
        match prefijo:
            case "CMP":
                return Compacto(nombre, precio_base, valor, clave)
            case "SUV":
                return Suv(nombre, precio_base, valor, clave)
            case "VAN":
                return Van(nombre, precio_base, valor, clave)
            case _:
                raise ValueError(f"Prefijo de vehículo desconocido: {prefijo}")

    def __str__(self) -> str:
        return f"{self.clave} {self.nombre} (${self.precio_base:.2f}/día)"


class Capacidad:
    """Define el comportamiento base de las capacidades del vehículo.

    Proporciona valores neutros para los recargos y las etiquetas,
    finalizadno la cadena de llamadas cooperativas mediante super().
    """

    def recargo(self) -> float:
        """Devuelve el recargo neutro de las capacidades.

        Returns:
            float: Valor 0.0 que representa la ausencia de recargo.
        """
        return 0.0

    def etiquetas(self) -> list[str]:
        """Devuelve una lista vacía como base de las etiquetas de capacidades.

        Returns:
            list[str]: Lista vacía que permite acumular las etiquetas
                de las capacidades adicionales.
        """
        return []


class ConSeguro(Capacidad):
    """Representa la capacida de navegación GPS de un vehículo.

    Agrega un recargo a la tarifa de renta y una etiqueta
    que permite identificar la presencia de esta capacidad.
    """


    RECARGO: ClassVar[float] = 0.12  # TODO E05: valor por deducir de los ejemplos (§6)

    def recargo(self) -> float:
        """Calcula el recargo acumulado por la capacidad de GPS.
        
        Returns:
            float: Suma del"""
        # TODO E05: implementar `ConSeguro.recargo`
        #raise NotImplementedError
        return ConSeguro.RECARGO + super().recargo()

    def etiquetas(self) -> list[str]:
        """Devuelve una lista vacía como base de las etiquetas de capacidades.
        Returns:
            lista[str]: Lista vacía que permite acumular las etiquetas
                de las capacidades adicionales.
        """
        # TODO E05: implementar `ConSeguro.etiquetas`
        #raise NotImplementedError
        return ["con_seguro", * super().etiquetas()]


class ConGps(Capacidad):
    """Representa la capacidad de navegación GPS de un vehículo.

    Agrega un recargo a la tarifa de renta y una etiqueta
    que permite identificar la presencia de esta capacidad.
    """

    RECARGO: ClassVar[float]  = 0.03 # TODO E05: valor por deducir de los ejemplos (§6)

    def recargo(self) -> float:
        """Calcula el recargo acumulado por la capacidad de GPS.

        Returns:
            float: Suma del recargo del GPS y los recargos
                heredados según la cadena de super().
        """
        # TODO E05: implementar `ConGps.recargo`
        #raise NotImplementedError
        return ConGps.RECARGO + super().recargo()

    def etiquetas(self) -> list[str]:
        """Agrega la etiqueta de GPS a las  capacidades del vehículo.

        Returns:
            list[str]: Lista que contiene la etiqueta "con_gps
                y las etiquetas de las demás capacidades.
        """
        # TODO E05: implementar `ConGps.etiquetas`
        #raise NotImplementedError
        return ["con_gps", * super().etiquetas()]


class Compacto(ConSeguro, Vehiculo):
    """Representa un vehículoo compacto con capacidad de seguro.

    Hereda las características generales de Vehiculo y la
    capacidad de seguro de ConSeguro.

    Su atributo característico es la cilindrada del motor,
    expresada en centímetros cúbicos, entre 800 y 1600.
    """
    # TODO E05: declarar las capacidades que hereda y su orden (§6 y prueba 05)

    PREFIJO: ClassVar[str] = "CMP"
    MINIMO: ClassVar[int] = 800
    MAXIMO: ClassVar[int] = 1600
    ESCALA: ClassVar[int] = 4000 # TODO E05: valor por deducir de los ejemplos (§6)

    def __init__(self, nombre: str, precio_base: float, cilindrada_cc: int, clave: str | None = None) -> None:
        """Inicializa un vehículo compacto con sus caractrísticas.

        Args:
            nombre (str): Nombre descriptivo del vehículo.
            precio_base (float): Precio diario de renta, mayor que cero.
            cilindrada_cc (int): cilindrada del motor en centímetros
                cúbicos, entre 800 y 1600.
            clave (str | None): Clave existente del vehículo.
                si es None, se genera una nueva clase.

        Raises:
            ValueError: Si la cilindrada está fuera del rango
                permitido, el nombre está vacío, el precio no es
                positivo o la clave es inválida.
        """
        # TODO E05: implementar `Compacto.__init__`
        #raise NotImplementedError
        self.cilindrada_cc = cilindrada_cc
        super().__init__(nombre, precio_base, clave)

    @property
    def cilindrada_cc(self) -> int:
        """Devuelve la cilindrada del motor del vehículo compacto.

        Returns:
            int: Cilindrada del motor en centímetros cúbicos,
                con un valor entre 800 y 1600.
        """
        # TODO E05: implementar `Compacto.cilindrada_cc`
        #raise NotImplementedError
        return self._cilindrada_cc

    @cilindrada_cc.setter
    def cilindrada_cc(self, valor: int) -> None:
        """Asigna la cilindrada del vehículo después de validarla.

        Args:
            valor (int): cilindrada del motor en centímetros
                cúbicos, entre 800 y 1600.

        Raises:
            ValueError: Si la cilindrada no es un númeero entero
                 o se encuentra fuera del rango permitido.
        """
        # TODO E05: implementar `Compacto.cilindrada_cc`
        #raise NotImplementedError
        if type(valor) is not int or not self.MINIMO  <= valor  <= self.MAXIMO:
            raise ValueError(
                "La cilindrada debe estar entre 800 y 1600"
            )
        self._cilindrada_cc = valor

    def factor(self) -> float:
        """Calcula el factor de tarifa según la cilindrada del vehículo.

        Returns:
            float: Factor multiplicado calculado a partir de
                la cilindrada del motor y la constante ESCALA.
        """
        # TODO E05: implementar `Compacto.factor`
        #raise NotImplementedError
        return 1 + self._cilindrada_cc / self.ESCALA

    def valor_atributo(self) -> int:
        """Devuelve la cilindrada como atributo característico del compacto.

        Returns:
            int: Cilindrada del motor en centímetros cúbicos,
                utilizada para la persistencia del vehículo.
        """
        # TODO E05: implementar `Compacto.valor_atributo`
        #raise NotImplementedError
        return self.cilindrada_cc

class Suv(ConGps,Vehiculo):
    """Representa una camioneta SUV con capacidad de GPS.

    Hereda las características generales de Vehiculo y
    la capacidad de navegación GPS de ConGps.

    Su atributo característico es el número de plazas,
    que debe encontrarse entre 5 y 8.
    """
    # TODO E05: declarar las capacidades que hereda y su orden (§6 y prueba 05)

    PREFIJO: ClassVar[str] = "SUV"
    MINIMO: ClassVar[int] = 5
    MAXIMO: ClassVar[int] = 8
    ESCALA: ClassVar[int] = 10 # TODO E05: valor por deducir de los ejemplos (§6)

    def __init__(self, nombre: str, precio_base: float, plazas: int, clave: str | None = None) -> None:
        """Inicializa una camioneta SUV con sus características.

        Args:
            nombre (str): Nombre descriptivo del vehículo.
            precio_base (float): Precio diario de renta, mayor que cero.
            plazas (int): Número de plazas del vehículo,
                entre 5 y 8.
            clave (str | None): Clave existente del vehículo.
                si es None, se genera una nueva clave.

        Raises:
            ValueError: Si las plazas no son un entero entre 5 y 8,
                el nombre está vacío, el precio no es positivo
                o la clave es inválida.
        """
        # TODO E05: implementar `Suv.__init__`
        #raise NotImplementedError
        self.plazas = plazas
        super().__init__(nombre, precio_base, clave)

    @property
    def plazas(self) -> int:
        """Devuelve el número de plazas de la camioneta SUV.

        Returns:
            int: Número de plazas del vehículo,
                con un valor entre 5 y 8.
        """
        # TODO E05: implementar `Suv.plazas`
        #raise NotImplementedError
        return self._plazas

    @plazas.setter
    def plazas(self, valor: int) -> None:
        """Asigna el número de plazas de la camioneta SUV.

        Args:
            valor (int): Número de plazas que se desea asignar,
                entre 5 y 8.
        Raises:
            ValueError: Si el valor no es un número entero
                o está fuera del rango permitido.
        """
        # TODO E05: implementar `Suv.plazas`
        #raise NotImplementedError
        if type(valor) is not int or not self.MINIMO  <= valor  <= self.MAXIMO:
            raise ValueError("Las plazas deben estar entre 5 y 8")
        self._plazas = valor

    def factor(self) -> float:
        """Calcula el factor de tarifa según el número de plazas de la SUV.

        Returns:
            float: Fator multiplicativo calculado a partir
                del número de plazas y la constante ESCALA.
        """
        # TODO E05: implementar `Suv.factor`
        #raise NotImplementedError
        return 1 + self.plazas / self.ESCALA

    def valor_atributo(self) -> int:
        """Devuelve el número de plazas como atributo característico de la SUV.

        Returns:
            int: Número de plazas de vehículo, utilizando
                para su persistencia.
        """
        # TODO E05: implementar `Suv.valor_atributo`
        #raise NotImplementedError
        return self.plazas

class Van(ConSeguro, ConGps, Vehiculo):
    """Representa una van con capacidades de seguro y GPS.

    Hereda las características generales de Vehiculo y
    las capacidades adicionales de ConSeguro y ConGps.

    Su atributo característico es la capacidad de carga,
    expresada en kilogramos, entre 500 y 3500.
    """

    # TODO E05: declarar las capacidades que hereda y su orden (§6 y prueba 05)

    PREFIJO: ClassVar[str] = "VAN"
    MINIMO: ClassVar[int] = 500
    MAXIMO: ClassVar[int] = 3500
    ESCALA: ClassVar[int] = 5000 # TODO E05: valor por deducir de los ejemplos (§6)

    def __init__(self, nombre: str, precio_base: float, carga_kg: int, clave: str | None = None) -> None:
        """Inicializa una van con sus características de renta y carga.

        Args:
            nombre (str): Nombre descriptivo de vehículo.
            precio_base (float): Precio diario de renta, mayor que cero.
            carga_kg (int): Capacidad de carga en kilogramos,
                entre 500 y 3500.
            clave (str | None): Clave existente del vehículo.
                Si es None, se genera una nueva clave.

            Raises:
                ValueError: Si la carga no es un entero entre 500 y 3500,
                    el nombre está vacío, el precio no es positivo
                    o la clave es inválida.
            """
        # TODO E05: implementar `Van.__init__`
        #raise NotImplementedError
        self.carga_kg = carga_kg
        super().__init__(nombre, precio_base, clave)

    @property
    def carga_kg(self) -> int:
        """Devuelve la capacidad de carga de la van en kilogramos.

        Returns:
            int: Capacidad de carga del vehículo, con un
                valor entre 500 y 3500 kilogramos.
        """
        # TODO E05: implementar `Van.carga_kg`
        #raise NotImplementedError
        return self._carga_kg

    @carga_kg.setter
    def carga_kg(self, valor: int) -> None:
        """Asigna la capacidad de carga de la van después de validarla.

        Args:
            valor (int): Capacidad de la carga en kilogramos,
                entre 500 y 3500.

        Raises:
            ValueError: Si la carga no es un número entero
                o se encuentra fuera del rango permitido.
        """
        # TODO E05: implementar `Van.carga_kg`
        #raise NotImplementedError
        if type(valor) is not int or not self.MINIMO  <= valor  <= self.MAXIMO:
            raise ValueError(
                "La carga debe estar entre 500 y 3500 kg"
            )
        self._carga_kg = valor

    def factor(self) -> float:
        """Calcula el factor de tarifa según la capacidad de carga de la van.

        Returns:
            float: Factor multiplicativo calculado a partir
                de la capacidad de carga y la constante ESCALA.
        """
        # TODO E05: implementar `Van.factor`
        #raise NotImplementedError
        return 1 + self.carga_kg / self.ESCALA

    def valor_atributo(self) -> int:
        """Devuelve la capacidad de carga como atributo característico de la van.

        Returns:
            int: Capacidad de carga expresada en kilogramos,
                utilizada para la persistencia del vehículo.
        """
        # TODO E05: implementar `Van.valor_atributo`
        #raise NotImplementedError
        return self.carga_kg

    def recargo(self) -> float:
        """Calcula el recargo total de la van por seguro y GPS.

        Resuelve explícitamente la coincidencia del método recargo()
        en las capacidades heredadas, sumando ambos porcentajes.

        Returns:
            float: Suma de los recargos correspondientes al
                seguro y al GPS, expresada como proporción decimal.
        """
        # TODO E05: implementar `Van.recargo`
        #raise NotImplementedError
        return ConSeguro.RECARGO + ConGps.RECARGO
