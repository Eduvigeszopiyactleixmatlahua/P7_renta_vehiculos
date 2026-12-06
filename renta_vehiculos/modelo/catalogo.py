"""Gestiona el catálogo de vehículo disponibles en la flotilla.

E09 implementa una relación de agregación entre la flotilla
y los vehículos, permitiendo registrar, consultar, eliminar,
buscar y ordenar los elementos.

E10 incorpora una clase local para generar un resumen
de vehículos agrupados por tipo.

Referencias:
    construccuin05.py: Parámetros * args y **kwargs.
    demo.py: Relación de agregación entre objetos.
    jerarquia13.py: Clases anidadas y local.
    p10_match.py: Selección de casos mediante match.
"""

from .elemento import Vehiculo


class Flotilla:
    """Representa un catálogo de vehículo mediante agregación.

    Administra una colección de vehículos existentes,
    permitiendo agregarlos, buscarlos, consultarlos,
    ordenarlos y retirarlos.

    Cada vehículo se identifica mediante su Clave única.

    Atributes:
        _vehiculos (dict[str, Vehiculo]): Diccionario interno
            que relaciona la clave de cada vehículo
            con su objeto correspondiente.
    """

    def __init__(self, *vehiculos: Vehiculo) -> None:
        """Inicializa una flotilla con cero o más vehículos.

        Crea una colección interna para almacenar los vehículos
        por su clave e incorpora los objetos recibidos.

        Args:
            *vehiculos (Vehiculo): Cantidad variable de vehículos
                existentes que se desean registrar.

        Raises:
            ValueError: Si se intenta registrar una clave repetida.
        """
        # TODO E09: implementar `Flotilla.__init__`
        #raise NotImplementedError
        self._vehiculos: dict[str, Vehiculo] = {}
        self.agregar(*vehiculos)

    def agregar(self, *vehiculos: Vehiculo) -> int:
        """Agrega uno o varios vehículos al catálogo de la flotilla.

        Recibe una cantidad variable de vehículos y los almacena
        en un diccionario utilizando sus claves como identificadores.
        Rechaza las claves que ya se encuentran registradas.

        Args:
            *vehiculos (Vehiculos): Vehiculos que se desean agregar
                a la flotilla.

        Returns:
            int: Cantidad de vehículo agregados correctamente.

        Raises:
            ValueError: Si la clave de un vehículo ya está registrada.
        """
        # TODO E09: implementar `Flotilla.agregar`
        #raise NotImplementedError
        agregados = 0

        for vehiculo in vehiculos:
            if vehiculo.clave in self._vehiculos:
                raise ValueError("Ya existe un vehículo con esa clave")

            self._vehiculos[vehiculo.clave] = vehiculo
            agregados += 1

        return agregados

    def obtener(self, clave: str) -> Vehiculo:
        """Busca y devuelve un vehículo registrado en la flotilla.

        Utiliza la clave proporcionada para consultar el diccionario
        interno de vehículos.

        Args:
            clave (str): Identificador del vehículo que se desea buscar.

        Returns:
            Vehiculo: Objeto asociado a la clave proporcionada.

        Returns:
            Vehiculo: Objeto asociado a la clave proporcionada.

        Raises:
            KeyError: Si la clave no existe en el catálogo.
        """
        # TODO E09: implementar `Flotilla.obtener`
        #raise NotImplementedError
        return self._vehiculos[clave]

    def quitar(self, clave: str) -> Vehiculo:
        """Retirar un vehículo registrado en la flotilla.

        Busca el vehículo mediante su Clave, elimina su entrada
        del catálogo y devuelve el objeto correspondiente.

        Args:
            clave (str): Identificador del vehículo que se desea retirar.

        Raises:
            KeyError: Si la clave no existe en la flotilla.
        """
        # TODO E09: implementar `Flotilla.quitar`
        #raise NotImplementedError
        return self._vehiculos.pop(clave)

    def todos(self) -> tuple[Vehiculo, ...]:
        """Devuelve todos los vehículos registrados en la flotilla.

        Crea una tupla con los vehículos almacenados en el
        diccionario interno, respetando su orden de inserción.

        Returns:
            tuple[Vehiculo, ...]: Colección de vehículos
                que no permite agregar ni eliminar elementos.
        """
        # TODO E09: implementar `Flotilla.todos`
        #raise NotImplementedError
        return tuple(self._vehiculos.values())

    def __len__(self) -> int:
        """Devuelve la cantidad de vehículos de la flotilla.

        Permite utilizar la función len() directamente
        sobre una instancia de Flotilla.

        Returns:
            int: Número de vehículos registrados.
        """
        # TODO E09: implementar `Flotilla.__len__`
        #raise NotImplementedError
        return len(self._vehiculos)

    def buscar(self, **criterios: object) -> list[Vehiculo]:
        """Busca vehículos utilizando criterios opcionales.

        Permite filtrar por tipo, texto contenido en el nombre
        y precio base máximo. Los criterios proporcionados
        se aplican conjuntamente.

        Args:
            **criterios (object): Filtros de búsqueda permitidos:
            tipo (str): Tipo de vehículo.
            texto (str): Texto que se busca en el nombre.
            precio_max (int | float): Precio base máximo.

        Returns:
            list[Vehiculo]: Vehiculos que cumplen todos los criterios proporcionados.

        Raises:
            ValueError: Si se proporciona un criterio desconocido
                o un valor de tipo incorrecto.
        """
        # TODO E09: implementar `Flotilla.buscar`
        #raise NotImplementedError
        tipo: str | None = None
        texto: str | None = None
        precio_max: int | float | None = None

        for criterio, valor in criterios.items():
            match criterio:
                case "tipo":
                    if valor is not None and not isinstance(valor, str):
                        raise ValueError("El tipo debe ser una cadena")
                    tipo = valor

                case "texto":
                    if valor is not None and not isinstance(valor, str):
                        raise ValueError("El texto debe ser una cadena")
                    texto = valor

                case "precio_max":
                    if valor is not None and(
                        isinstance(valor, bool)
                        or not isinstance(valor, (int, float))
                    ):
                        raise ValueError("El precio máximo debe ser numérico")
                    precio_max = valor

                case _:
                    raise ValueError(f"Criterio desconocido: {criterio}")

        encontrados: list[Vehiculo] = []

        for vehiculo in self._vehiculos.values():
            if tipo is not None and vehiculo.tipo != tipo:
                continue

            if texto is not None and texto.casefold() not in vehiculo.nombre.casefold():
                continue

            if precio_max is not None and vehiculo.precio_base > precio_max:
                continue

            encontrados.append(vehiculo)
        return encontrados

    def ordenados(self, por: str = "nombre", descendente: bool = False) -> list[Vehiculo]:
        """Devuelve los vehículos  ordenados según un criterio.

        Permite ordenar los vehículos por nombre, precio base
        o clave, en orden ascendente o descendente.

        Utiliza sorted() con expresiones lambda
        para seleccionar el atributo de comparación.

        Args:
            por (str): Criterio de ordenamiento: "nombre",
                "precio" o "clave". Por defecto, "nombre".
            descendente (bool): Indica si el orden debe ser
                descendente. Por defecto, False.

        Returns:
            list[Vehiculo]: Nueva lista de vehículos ordenados.

        Raises:
            ValueError: Si el criterio no está permitido.
        """
        # TODO E09: implementar `Flotilla.ordenados`
        #raise NotImplementedError
        match por:
            case "nombre":
                return sorted(self._vehiculos.values(), key=lambda v:v.nombre, reverse=descendente)

            case "precio":
                return sorted(self._vehiculos.values(), key= lambda v: v.precio_base, reverse =descendente)

            case "clave":
                return sorted(self._vehiculos.values(), key=lambda  v: v.clave, reverse=descendente)

            case _:
                raise ValueError("Criterio de ordenamiento desconocio")

    def resumen_por_tipo(self) -> dict[str, int]:

        """Genera un resumen de vehículo agrupados por tipo.

        Utiliza una clase local llamada Acumulador para
        contabilizar las apariciones de cada tipo de vehículo.

        Return:
            dict[str, int]: Diccionario que relaciona cada
                tipo de vehículo con su cantidad registrada.
        """

        class Acumulador:
            # TODO E10: implementar `Flotilla.resumen_por_tipo`
            """Acumula la cantidad de vehículos de cada tipo.

            Se define localmente dentro de resumen_por_tipo()
            para llevar el conteo de los vehículos.

            Attributes:
                cuentas (dict[str, int]): Diccionario que almacena
                    la cantidad registrada para cada tipo
            """

            def __init__(self) -> None:
                """Incrementa el contador de un tipo de vehículo.

                Args:
                    tipo (str): Tipo de vehículo cuyo contador
                        se desea incrementar.
                """
                self.cuentas: dict[str, int] = {}

            def sumar(self, tipo: str) -> None:
                """Incrementa el contador de un tipo de vehículo.

                Args:
                    tipo (str): Tipo cuyo contador se incrementará.
                """
                self.cuentas[tipo] = self.cuentas.get(tipo, 0) + 1

        acumulador = Acumulador()
        for vehiculo in self._vehiculos.values():
            acumulador.sumar(vehiculo.tipo)

        return acumulador.cuentas
