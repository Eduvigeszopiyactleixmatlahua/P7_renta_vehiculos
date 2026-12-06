"""E02. Contrato raíz del dominio Renta de vehículos.

Abstracción (Booch): define QUÉ se puede pedir a todo objeto cotizable,
sin decir CÓMO. Referencias: jerarquia06.py (ABC y @abstractmethod),
construccion09.py (@classmethod y @staticmethod), construccion01.py
(atributos de clase).
"""

from abc import ABC, abstractmethod
from typing import ClassVar


class Tarifable(ABC):
    """Define el contrato para cualcular tarifas de renta de vehículos.
    Establece las operaciones de cotización y los valores generales de
    moneda e IVA que utilizan sus subclase."""

    MONEDA: ClassVar[str] = "MXN"
    IVA: ClassVar[float] = 0.16

    def cotizar(self, dias: int) -> float:
        """Calcular la tarifa de renta según el número de días.
        Args:
            Días (int): número de días de renta, mayor o igual a 1.
        Returns:
            float: Importe de la renta redondeado a dos decimales.
        Raises:
            ValueError: si los días no son un entero o son menores que 1.
        """
        # TODO E02: implementar `Tarifable.cotizar`
        #modelo responsable de mantener las reglas de negocio
        # interfaz decide como comunicar los errores del usuario
        if type(dias) is not int or dias < 1:
            raise ValueError("Los días deben ser un entero mayor o igual a 1")
        return self.redondear(self._calcular(dias)) #template method
        #raise NotImplementedError

    def cotizar_con_iva(self, dias: int) -> float:
        """Calcula el importe de la renta con IVA incluido.
        Args:
            dias(int): número de días de renta, mayor o igual a 1.
        Returns:
            float: importe total con IVA, redondeado a dos decimales.
        Raises:
            ValueError: si los días no son un entero o son menores que 1.
        """
        # TODO E02: implementar `Tarifable.cotizar_con_iva`
        #raise NotImplementedError
        subtotal = self.cotizar(dias)
        total = subtotal * (1+ self.IVA)

        return self.redondear(total)

    @abstractmethod
    def _calcular(self, dias: int) -> float:
        """Define el cálculo específico de la tarifa de renta.
        Args:
            dias (int): número de días de renta.
        Returns:
            float: importe calculado antes del redondeo final."""

    @staticmethod
    def redondear(valor: float) -> float:
        """Redondea un valor numérico a dos decimales.
        Args:
        valor (float): número que se desea redondear.
        Returns:
            float: valor númerico redondeado a dos decimales."""
        # TODO E02: implementar `Tarifable.redondear`
        #raise NotImplementedError
        return round(valor, 2)

    @classmethod
    def moneda(cls) -> str:
        """Devuelve la moneda utilizada para las cotizaciones.
        Returns:
            str: Código de la moneda definida en la clase.
            """
        # TODO E02: implementar `Tarifable.moneda`
        #raise NotImplementedError
        return cls.MONEDA
