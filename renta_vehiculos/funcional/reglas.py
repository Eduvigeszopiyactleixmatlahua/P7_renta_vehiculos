"""Define reglas funcionales para evaluar y filtrar vehículos.

Implementa objetos invocables que ppermiten evaluar condiciones
sobre vehísulos y combinar reglas lógicas mediante conjugación,
disyunción y negación.

También proporciona fábricas de reglas y funciones de orden
superior para filtrar y transformar colecciones de vehículos.

Referencias:
    construccion15.py: Objetos invocables mediante __call__.
    jerarquia10b.py: Funciones como valores.
    Ejemplo de lambda: Funciones anónimas y captura de variables.
"""

from collections.abc import Callable, Iterable

from ..modelo.elemento import Vehiculo

Predicado = Callable[[Vehiculo], bool]


class Regla:
    """Representa una condición funcional aplicable a vehículos.

    Almacena un predicado y un nombre descriptivo.
    Permite evaluar vehículos mediante __call__ y combinar
    condiciones utilizando operaciones lógicas.

    Attributes:
        _predicado (Predicado): Función que recibe un vehículo
            y devuelve True o False.
        nombre (str): Nombre descriptivo de la regla
    """

    def __init__(self, predicado: Predicado, nombre: str = "regla") -> None:
        """Inicializa una regla con su condición y nombre.

        Args:
            predicado (Predicado): Función que evalúa un vehículo
                y devuelve un valor booleano.
            nombre (str): Nombre descriptivo de la regla.
                por defecto, "regla".
        """
        self._predicado = predicado
        self.nombre = nombre

    def __call__(self, vehiculo: Vehiculo) -> bool:
        """Evalúa si un vehículo cumple la condición de la regla.

        Ejecuta el predicado almacenado utilizando el vehículo
        proporcionado y devuelve el resultado de su evaluación.

        Args:
            vehiculo (Vehiculo): Vehículo que se desea evaluar.

        Returns:
            bool: True si el vehículo cumple la condición;
                False en caso contrario.
        """
        # TODO E11: implementar `Regla.__call__`
        #raise NotImplementedError
        return self._predicado(vehiculo)

    def y(self, otra: "Regla") -> "Regla":
        """Combina dos reglas mediante una conjugación lógica.

        Crea una nueva regla utilizando una función lambda
        que captura las referencias a self y otra.

        El resultado es verdadero únicamente cuando ambas
        reglas se cumplen para el mismo vehículo.

        Args:
            otra (Regla): Regla que se desea combinar con la actual.

        Returns:
            Regls: Nueva instancia que representa la operación
                lógica And entre ambas reglas.
        """
        # TODO E11: implementar `Regla.y`
        #raise NotImplementedError
        return Regla(lambda vehiculo: self(vehiculo) and otra(vehiculo), f"{self.nombre} y {otra.nombre}")


    def o(self, otra: "Regla") -> "Regla":
        """Combina dos reglas mediante una disyunción lógica.

        Crea una nueva regla utilizando una función lambda
        que captura las referencias a self y otra.

        El resultado es verdadero cuando al menos una
        de las reglas se cumple para el vehículo.

        Args:
            otra (Regla): Regla que se desea combinar con la actual.

        Returns:
            Regla: Nueva instancia que representa la operación
            lógica OR entre ambas reglas.
        """
        # TODO E11: implementar `Regla.o`
        #raise NotImplementedError
        return Regla(lambda vehiculo: self(vehiculo) or otra(vehiculo),
                     f"{self.nombre} o {otra.nombre}")

    def negar(self) -> "Regla":
        """Crea una nueva regla que niega la condición actual.

        Utiliza una función lambda que captura la referencia
        a la regla original y aplica el operador lógico not.

        Returns:
            Regla: Nueva regla que devuelve el resultado
                contrario al de la regla original.
        """
        # TODO E11: implementar `Regla.negar`
        #raise NotImplementedError
        return Regla(lambda vehiculo: not self(vehiculo), f"NO ({self.nombre})")
    def __str__(self) -> str:
        """Devuelve el nombre descriptivo de la regla.

        Permite representar la regla mediante una cadena
        cuando se utiliza print() o str().

        Returns:
            str: Nombre asignado a la regla.
        """
        return self.nombre


def precio_maximo(limite: float) -> Regla:
    """Crea una regla que verifica ell precio máximo de un vehículo.

    Contruye una instancia de Regla mediante una función
    lambda que captura el límite proporcionada.

    La regla comprueba que el precio base del vehículo
    sea menor o igual al valor establecido.

    Args:
        limite (float): Precio base máximo permitido.

    Returns:
        Regla: Nueva regla que evalúa si el precio base
            de un vehículo no supera el límite indicado.
    """
    # TODO E11: implementar `precio_maximo`
    #raise NotImplementedError
    return Regla(lambda vehiculo: vehiculo.precio_base  <= limite, f"Precio máximo {limite}")

def de_tipo(prefijo: str) -> Regla:
    """Crea una regla que identifica vehículo por su tipo.

    Construye una instancia de Regla mediante una función
    lambda que captura el prefijo propotcionado.

    Args:
        prefijo (str): Identificador del tipo de vehículo
            que se desea evaluar.

    Returns:
        Regla: Nueva regla que devuelve True cuando el tipo
            del vehículo coincide con el prefijo indicado.
    """
    # TODO E11: implementar `de_tipo`
    #raise NotImplementedError
    return Regla(lambda vehiculo: vehiculo.tipo == prefijo, f"Tipo  {prefijo}")

def filtrar(vehiculos: Iterable[Vehiculo], regla: Callable[[Vehiculo], bool]) -> list[Vehiculo]:
    """Selecciona los vehículo que cumplen una regla.

    Recibe una colección iterable de vehículo y una función
    que evalúa cada elemento mediante un resultado booleano.

    Args:
        vehiculos (Iterable[Vehiculo]): Vehículos que se evaluarán.
        regla (Callble[Vehiculo], bool]): Función o regla
            que determina si cada vehículo cumple la condición.

    Returns:
        list[Vehiculo]: Vehículos para los que la regla
            devuelve True, conservando su orden de entreda.
    """
    # TODO E11: implementar `filtrar`
    #raise NotImplementedError
    return list(filter(regla, vehiculos))

def aplicar(vehiculos: Iterable[Vehiculo], funcion: Callable[[Vehiculo], float]) -> list[float]:
    """Transforma vehículos utilizando una función proporcionada.

    Recorre los vehículos y aplica una función a cada uno
    para obtener un resultado numérico.

    Args:
        vehiculos (Iterable[Vehiculo]): Vehículo que se procedarán.
        funcion (callable[[Vehiculo], float]): Función que recibe
            un vehículo y devuelve un valor decimal.

    Returns:
        list[float]:Resultados obtenidos al aplicar la función
            a cada vehículo, conservado el orden de entreda.
    """
    # TODO E11: implementar `aplicar`
    #raise NotImplementedError
    return list(map(funcion, vehiculos))
