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
        """Inicializa nombre, precio base y clave (se genera si es ``None``)."""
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
        """Identidad inmutable (solo lectura)."""
        # TODO E04: implementar `Vehiculo.clave`
        #raise NotImplementedError
        return self.__clave

    @property
    def nombre(self) -> str:
        """Nombre descriptivo, no vacío."""
        # TODO E04: implementar `Vehiculo.nombre`
        #raise NotImplementedError
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        # TODO E04: implementar `Vehiculo.nombre`
        #raise NotImplementedError
        nombre_limpio = valor.strip()

        if not nombre_limpio:
            raise ValueError("El nombre no puede estar vacío")
        self._nombre = nombre_limpio

    @property
    def precio_base(self) -> float:
        """Precio base por día, estrictamente positivo."""
        # TODO E04: implementar `Vehiculo.precio_base`
        #raise NotImplementedError
        return self._precio_base

    @precio_base.setter
    def precio_base(self, valor: float) -> None:
        # TODO E04: implementar `Vehiculo.precio_base`
        #raise NotImplementedError
        if valor  <= 0:
            raise ValueError("El precio base debe ser mayor que cero")
        self._precio_base = float(valor)

    @property
    def tipo(self) -> str:
        """Prefijo del subtipo (propiedad calculada)."""
        return self.PREFIJO

    def recargo(self) -> float:
        """Recargo por capacidades; la base no tiene ninguno."""
        return 0.0

    @abstractmethod
    def factor(self) -> float:
        """Factor multiplicativo propio del subtipo."""

    @abstractmethod
    def valor_atributo(self) -> int:
        """Valor del atributo distintivo del subtipo (para persistencia)."""

    def _calcular(self, dias: int) -> float:
        """Tarifa del subtipo por ``dias`` (fórmula: §6 del DOCX, por deducir)."""
        # TODO E04: implementar `Vehiculo._calcular`
        #raise NotImplementedError
        subtotal = self.precio_base * dias
        importe_factor = subtotal * self.factor()
        total = importe_factor * (1 + self.recargo())

        return total

    def copiar(self) -> "Vehiculo":
        """Crea un objeto equivalente con clave NUEVA (identidad distinta)."""
        # TODO E05: implementar `Vehiculo.copiar`
        raise NotImplementedError

    @staticmethod
    def crear(
        prefijo: str, nombre: str, precio_base: float, valor: int, clave: str | None = None
    ) -> "Vehiculo":
        """Fábrica polimórfica: reconstruye el subtipo correcto según el prefijo.

        Raises:
            ValueError: si el prefijo no corresponde a ningún subtipo.
        """
        # TODO E05: implementar `Vehiculo.crear`
        raise NotImplementedError

    def __str__(self) -> str:
        return f"{self.clave} {self.nombre} (${self.precio_base:.2f}/día)"


class Capacidad:
    """Raíz de las capacidades: termina la cadena cooperativa de ``super()``."""

    def recargo(self) -> float:
        """Recargo neutro."""
        return 0.0

    def etiquetas(self) -> list[str]:
        """Etiquetas acumuladas por la cadena de ``super()``."""
        return []


class ConSeguro(Capacidad):
    """Capacidad: cobertura amplia."""

    RECARGO: ClassVar[float]  # TODO E05: valor por deducir de los ejemplos (§6)

    def recargo(self) -> float:
        # TODO E05: implementar `ConSeguro.recargo`
        raise NotImplementedError

    def etiquetas(self) -> list[str]:
        # TODO E05: implementar `ConSeguro.etiquetas`
        raise NotImplementedError


class ConGps(Capacidad):
    """Capacidad: navegador GPS."""

    RECARGO: ClassVar[float]  # TODO E05: valor por deducir de los ejemplos (§6)

    def recargo(self) -> float:
        # TODO E05: implementar `ConGps.recargo`
        raise NotImplementedError

    def etiquetas(self) -> list[str]:
        # TODO E05: implementar `ConGps.etiquetas`
        raise NotImplementedError


class Compacto(Vehiculo):
    """Auto compacto. Atributo ``cilindrada_cc`` (centímetros cúbicos) entre 800 y 1600."""

    # TODO E05: declarar las capacidades que hereda y su orden (§6 y prueba 05)

    PREFIJO: ClassVar[str] = "CMP"
    MINIMO: ClassVar[int] = 800
    MAXIMO: ClassVar[int] = 1600
    ESCALA: ClassVar[int]  # TODO E05: valor por deducir de los ejemplos (§6)

    def __init__(self, nombre: str, precio_base: float, cilindrada_cc: int, clave: str | None = None) -> None:
        # TODO E05: implementar `Compacto.__init__`
        raise NotImplementedError

    @property
    def cilindrada_cc(self) -> int:
        """centímetros cúbicos."""
        # TODO E05: implementar `Compacto.cilindrada_cc`
        raise NotImplementedError

    @cilindrada_cc.setter
    def cilindrada_cc(self, valor: int) -> None:
        # TODO E05: implementar `Compacto.cilindrada_cc`
        raise NotImplementedError

    def factor(self) -> float:
        """Factor propio del subtipo; depende de ``cilindrada_cc`` y de ``ESCALA``."""
        # TODO E05: implementar `Compacto.factor`
        raise NotImplementedError

    def valor_atributo(self) -> int:
        # TODO E05: implementar `Compacto.valor_atributo`
        raise NotImplementedError


class Suv(Vehiculo):
    """Camioneta SUV. Atributo ``plazas`` (plazas) entre 5 y 8."""

    # TODO E05: declarar las capacidades que hereda y su orden (§6 y prueba 05)

    PREFIJO: ClassVar[str] = "SUV"
    MINIMO: ClassVar[int] = 5
    MAXIMO: ClassVar[int] = 8
    ESCALA: ClassVar[int]  # TODO E05: valor por deducir de los ejemplos (§6)

    def __init__(self, nombre: str, precio_base: float, plazas: int, clave: str | None = None) -> None:
        # TODO E05: implementar `Suv.__init__`
        raise NotImplementedError

    @property
    def plazas(self) -> int:
        """plazas."""
        # TODO E05: implementar `Suv.plazas`
        raise NotImplementedError

    @plazas.setter
    def plazas(self, valor: int) -> None:
        # TODO E05: implementar `Suv.plazas`
        raise NotImplementedError

    def factor(self) -> float:
        """Factor propio del subtipo; depende de ``plazas`` y de ``ESCALA``."""
        # TODO E05: implementar `Suv.factor`
        raise NotImplementedError

    def valor_atributo(self) -> int:
        # TODO E05: implementar `Suv.valor_atributo`
        raise NotImplementedError


class Van(Vehiculo):
    """Van de carga o pasajeros. Atributo ``carga_kg`` (kilogramos de carga) entre 500 y 3500."""

    # TODO E05: declarar las capacidades que hereda y su orden (§6 y prueba 05)

    PREFIJO: ClassVar[str] = "VAN"
    MINIMO: ClassVar[int] = 500
    MAXIMO: ClassVar[int] = 3500
    ESCALA: ClassVar[int]  # TODO E05: valor por deducir de los ejemplos (§6)

    def __init__(self, nombre: str, precio_base: float, carga_kg: int, clave: str | None = None) -> None:
        # TODO E05: implementar `Van.__init__`
        raise NotImplementedError

    @property
    def carga_kg(self) -> int:
        """kilogramos de carga."""
        # TODO E05: implementar `Van.carga_kg`
        raise NotImplementedError

    @carga_kg.setter
    def carga_kg(self, valor: int) -> None:
        # TODO E05: implementar `Van.carga_kg`
        raise NotImplementedError

    def factor(self) -> float:
        """Factor propio del subtipo; depende de ``carga_kg`` y de ``ESCALA``."""
        # TODO E05: implementar `Van.factor`
        raise NotImplementedError

    def valor_atributo(self) -> int:
        # TODO E05: implementar `Van.valor_atributo`
        raise NotImplementedError

    def recargo(self) -> float:
        """Colisión: ambas capacidades definen recargo(); resuélvela de forma explícita (regla: §6)."""
        # TODO E05: implementar `Van.recargo`
        raise NotImplementedError
