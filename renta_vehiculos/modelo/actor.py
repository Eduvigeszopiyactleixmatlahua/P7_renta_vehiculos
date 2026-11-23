"""E06. Actor del dominio y jerarquía de niveles.

Define  los niveles de descuento y los conductores del sistema.

Implementa una jerarquía de niveles mediante una clase abstracta y el patrón Singleton.
Tambien define al conductor, sus datos, validaciones y la delegación del descuento correspondiente.

Referencias:
    construccion08.py: Patrón Singleton mediante _new_.
    jerarquia07.py: Polimorfismo con clases abstractas.
    construccion09.py: Constructor alternativo con @classmethod.
    persona04.py: Encapsulación y propiedades de solo lectura.
"""

from abc import ABC, abstractmethod
from typing import ClassVar

from .clave import Clave


class Nivel(ABC):
    """Representa un nivel de conductor con un descuento específico.

    Define la estructura común para los niveles Básico, Plata y Oro.
    Cada subclase utiliza el patrón Singleton para conservar una
    única instancia y proporciona su propio porcentaje de descuento.

    Attributes:
        NOMBRE (ClassVar[str]: Nombre identificador del nivel.
        _instancia (ClassVar[Nivel | None]: Referencia a la instancia
            única de cada subclase. Inicialmente es None.
    """

    NOMBRE: ClassVar[str] = ""
    _instancia: ClassVar["Nivel | None"] = None

    def __new__(cls) -> "Nivel":
        """Crea o reutiliza la instancia única de cada subclase.

        Implementa el patrón Singleton para que cada nivel
        conserve una sola instancia.

        Returns:
            Nivel: Instancia única de la subclase solicitada
        """
        # TODO E06: implementar `Nivel.__new__`
        #raise NotImplementedError
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
        return cls._instancia

    @abstractmethod
    def descuento(self) -> float:
        """Define el porcentaje de descuento correspondiente al nivel.

        Las subclases deben implementar este método para devolver
        su porcentaje de descuento expresado como una fracción
        decimal entre 0.0 y 1.0.

        Returns:
            float: Fracción del descuento aplicable al conductor
            Fracción de descuento (0.0 a 1.0)
        """

    @staticmethod
    def desde_nombre(nombre: str) -> "Nivel":
        """Obtiene la instancia única del nivel indicado por su nombre.

        Acepta BASICO, PLATA u ORO, sin distinguir mayúsculas
        de minúsculas y eliminando los espacios extremos.

        Args:
            nombre (str): Nombre del nivel que se desea obtener.
        Returns:
            Nivel-. Instancia Singleton de nivel solicitado.
        Raises:
            ValueError: Si el nombre no corresponde a un nivel válido.
        Fábrica: ``"BASICO"``, ``"PLATA"`` u ``"ORO"`` → instancia única.
        """

        # TODO E06: implementar `Nivel.desde_nombre`
        #raise NotImplementedError
        match nombre.strip().upper():
            case "BASICO":
                return Basico()
            case "PLATA":
                return Plata()
            case "ORO":
                return Oro()
            case _:
                raise ValueError(
                    f"Nivel desconocido: {nombre}"
                )

    def __str__(self) -> str:
        """Devuelve la representación textual del nivel.

        Returns:
            str: Nombre del nivel, como BASICO, PLATA u ORO
        """

        return self.NOMBRE


class Basico(Nivel):
    """Representa el nivel básico de los conductores.

    Hereda de Nivel y proporciona un descuento del 0 %.
    Utiliza el patrón Singleton heredado de Nivel para
    conservar una única instancia de esta categoría.

    Attributes:
        NOMBRE (str): Identificador del nivel, establecido en BASICO.
        _instancia (Nivel | None): Referencia a la instancia
            única del nivel Básico, inicialmente None.
    """

    NOMBRE = "BASICO"
    _instancia = None

    def descuento(self) -> float:
        """Devuelve el porcentaje de descuento del nivel Básico.

        Returns:
            float: Descuento de 0.0, equivalente al 0.0 %
        """
        # TODO E06: implementar `Basico.descuento`
        #raise NotImplementedError
        return 0.0

class Plata(Nivel):
    """Representa el nivel intermedio de los conductores.

    Hereda de Nivel y proporciona un descuento del 5 %.
    Utiliza el patrón Singleton para mantener una única instancia
    de esta categoría.

    Attributes:
        NOMBRE (str): Identificador del nivel, establecido en PLATA.
        _instancia (Nivel | None): Instancia única del nivel Plata,
            inicialmente None.
    """

    NOMBRE = "PLATA"
    _instancia = None

    def descuento(self) -> float:
        """Devuelve el porcentaje de descuento del nivel Plata.

        Returns:
            float: Descuento de 0.05, equivalente al 5%.
        """
        # TODO E06: implementar `Plata.descuento`
        #raise NotImplementedError
        return 0.05

class Oro(Nivel):
    """Representa el nivel superior de los conductores.

    Hereda de Nivel y proporciona un descuento del 10 %.
    Utiliza el patrón Singleton para conservar una única
    instancia de esta categoría.

    Attributes:
        NOMBRE (str): Identificador del nivel, establecido en ORO.
        _instancia (Nivel | None): Referencia a la instancia
        Única del nivel Oro, inicialmente None.
    """

    NOMBRE = "ORO"
    _instancia = None

    def descuento(self) -> float:
        """Devuelve el porcentaje de descuento del nivel Oro.
        Returns:
            float: Descuento de 0.10, equivalente al 10 %.
        """
        # TODO E06: implementar `Oro.descuento`
        #raise NotImplementedError
        return 0.10

class Conductor:
    """Representa a una persona que renta vehículos.

    Administra la identidad, el nombre, el correo electrónico
    y el nivel de descuento del conductor.

    Attributes:
        PREFIJO (ClassVar[]): Prefijo CON utilizada en las claves.
        nombre (str): Nombre del conductor.
        correo (str): Correo electrónico del conductor.
        nivel (Nivel): Nivel de descuento asignado.
        clave (str): Identificador único de solo lectura.
    """

    PREFIJO: ClassVar[str] = "CON"

    def __init__(
        self, nombre: str, correo: str, nivel: Nivel | None = None, clave: str | None = None
    ) -> None:
        """Inicializa los datos y la identidad del conductor.
        Asigna el nombre, correo electrónico y nivel de descuento.
        Si no se proporciona un nivel, utiliza Basico().
        Genera una clave nueva o valida y registra la recibida.

        Args:
            nombre (str): Nombre del conductor, no vacío.
            correo (str): Correo con una sola @ y texto a ambos lados.
            nivel (Nivel | None): Nivel asignado. Si es None,
                se utiliza el nivel Basico.
            clave (str | None): Identificador del conductor.
                Si es None se genera automáticamente.
            Raises:
                ValueError: Si el nombre, correo, nivel o clave
                  no cumple las reglas de validación"""
        # TODO E06: implementar `Conductor.__init__`
        #raise NotImplementedError
        self.nombre = nombre
        self.correo = correo
        self.nivel = Basico() if nivel is None else nivel

        if clave is None:
            self.__clave = Clave.siguiente(self.PREFIJO)
        else:
            if(not Clave.es_valida(clave)
                or clave[:3] != self.PREFIJO):
                raise ValueError("Clave de conductor invalida")
            Clave.registrar(clave)
            self.__clave = clave

    @classmethod
    def desde_texto(cls, texto: str) -> "Conductor":
        """Crea un conductor a partir de una cadena de texto.

        Recibe el nombre, correo y nivel separados por un punto y coma,
        siguiendo el formato "Nombre; vorreo; NIVEL".

        Arg:
            texto (str): cadena que contiene los datos del conductor
        Returns:
            Conductor: Nueva instancia con los datos proporcionados.
        Raises:
            ValueError: Si el texto no contienen exactamente tres campos,
                el nivel es desconocido a  los datos son inválidos.
        """
        # TODO E06: implementar `Conductor.desde_texto`
        #raise NotImplementedError
        partes = [parte.strip() for parte in texto.split(";")]

        if len(partes) != 3:
            raise ValueError(
                "El formato debe ser Nombre; correo; NIVEL"
            )

        nombre, correo, nombre_nivel = partes

        nivel = Nivel.desde_nombre(nombre_nivel)

        return cls(nombre, correo, nivel)

    @property
    def clave(self) -> str:
        """Devuelve la clave única asignada al conductor

        Permite consultar la identidad del conductor mediante
        una propiedad de solo lectura.

        Returns:
            str: Identidicador del conductor con formato CON-0000.
        """
        # TODO E06: implementar `Conductor.clave`
        #raise NotImplementedError
        return self.__clave

    @property
    def nombre(self) -> str:
        """Devuelve el nombre registrado del conductor.

        Returns:
            str: Nombre del conductor sin espacios extremos
        """
        # TODO E06: implementar `Conductor.nombre`
        #raise NotImplementedError
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        """Valida y actualiza el nombre del conductor.

        Elimina los espacios al inicio y al final del nombre.

        Args:
            Valor (str): Nombre que se desea asignar al conductor.
        Raises:
            ValueError: Si el nombre está vacío o contiene
            únicamente espacios.
        """
        # TODO E06: implementar `Conductor.nombre`
        #raise NotImplementedError
        nombre_limpio = valor.strip()
        if not nombre_limpio:
            raise ValueError("El nombre no puede estar vacío")

        self._nombre = nombre_limpio

    @property
    def correo(self) -> str:
        """Devuelve el correo electrónico registrado del conductor.

        Returns:
            str: Correo electrónico validado y sin espacios extremos.
        """
        # TODO E06: implementar `Conductor.correo`
        #raise NotImplementedError
        return self._correo

    @correo.setter
    def correo(self, valor: str) -> None:
        """Valida y actualiza el correo electrónico del conductor.

        Elimina los espacios extremos y comprueba que el correo
        contenga exactamente una @ con texto antes y despúes.

        Args:
            valor (str): Correo electrónico que se desea asignar.
        Raises:
            ValueError: Si el correo no cumple el formato requerido.
        """
        # TODO E06: implementar `Conductor.correo`
        #raise NotImplementedError
        correo_limpio = valor.strip()

        if correo_limpio.count("@") !=1:
            raise ValueError("El correo debe contener una sola @")

        partes = correo_limpio.split("@")

        if not partes[0] or not partes[1]:
            raise ValueError("El correo debe tener texto antes y despúes de @")

        self._correo = correo_limpio

    @property
    def nivel(self) -> Nivel:
        """Devuelve el nivel de descuento asignado al conductor.

        Returns:
            Nivel: Instancia de Basico, Plata u Oro asociiada
                al conductor.
        """
        # TODO E06: implementar `Conductor.nivel`
        #raise NotImplementedError
        return self._nivel

    @nivel.setter
    def nivel(self, valor: Nivel) -> None:
        """Valida y actualiza el nivel de descuento del conductor.

        Args:
            Valor (Nivel): Instancia del nivel que se desea asignar.
        Raises:
            ValueError: Si el valor no es una instancia de Nivel.
        """
        # TODO E06: implementar `Conductor.nivel`
        #raise NotImplementedError
        if not isinstance(valor, Nivel):
            raise ValueError("El nivel debe ser una instancia de Nivel")

        self._nivel = valor

    def descuento(self) -> float:
        """Obtiene el descuento correspondiente al nivel del conductor.

        Delega la operación en el objeto Nivel asignado, utilizando
        polimorfismos para obtener el porcentaje correspondiente.

        Returns:
            ""float: Fracción de descuento  según el nivel del conductor.
        """
        # TODO E06: implementar `Conductor.descuento`
        #raise NotImplementedError
        return self.nivel.descuento()

    def __str__(self) -> str:
        """Devuelve la representación textual del conductor.

        Incluye su clave, nombre y nivel de descuento.

        Returns:
            str: Información del conductor con el formato
            "CON-0000 Nombre [NIVEL]".
        """
        return f"{self.clave} {self.nombre} [{self.nivel}]"
