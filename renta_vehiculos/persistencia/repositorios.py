"""E13. Repositorios SQLite con SQL explícito y mapeo de filas.

Este módulo implementa la capa de persistencia del sistema
de renta de vehículos mediante repositorios que permiten
guardar, consultar y reconstruir objetos en SQLite.

Define una clase base abstracta y genérica que establece
las operaciones comunes de persistencia, así como
repositorios especializados para vehículos, conductores
y contratos.

Utiliza sentencias SQL explícitas para insertar, actualizar
y recuperar registros de la base de datos.

El mapeo de filas permite reconstruir los objetos del modelo
a partir de los datos almacenados, conservando sus tipos
y relaciones.

Conceptos aplicados:
    - Persistencia de objetos mediante SQLite.
    - Abstracción y herencia mediante clases abstractas.
    - Programación genérica y anotaciones de tipos.
    - Polimorfismo en los repositorios especializados.
    - Operaciones SQL mediante execute y executemany.
    - Inserción o actualización mediante UPSERT.
    - Mapeo de filas SQLite a objetos del modelo.
    - Administración de transacciones.

Referencias:
    jerarquia06.py: Contratos mediante clases abstractas.
    elemento.py: Reconstrucción polimórfica de vehículos
        mediante Vehiculo.crear().
"""

import sqlite3
from abc import ABC, abstractmethod
from datetime import date

from ..modelo.actor import Conductor, Nivel
from ..modelo.elemento import Vehiculo
from ..modelo.transaccion import Contrato
from .conexion import transaccion


class Repositorio[T](ABC):
    """Define un contrato abstracto y genérico para repositorios SQLite.

    Establece las operaciones comunes de persistencia que deben
    implementar los repositorios de vehículos, conductores y
    contratos del sistema de renta.

    Utiliza un parámetro de tipo T para representar el tipo
    de objeto administrado por cada repositorio.

    Define métodos abstractos para guardar, obtner, listar
    y reconstruir objetos a partir de filas de SQLite.

    Attributes:
        _con (sqlite3.Connection): Conexión a la base de datos
            utilizada por las operaciones del repositorio.
    """

    def __init__(self, con: sqlite3.Connection) -> None:
        """Inicializa el repositorio con una conexión SQLite.

        Almacena la conexión a la base de datos para que
        los repositorios derivados puedan ejecutar
        operaciones de persistencia.
        Args:
            con (sqlite3.Connection): Conexión activa
                con la base de datos SQLite.
        """
        self._con = con

    @abstractmethod
    def guardar(self, objeto: T) -> None:
        """Define la operación para guardar o actualizar un objeto.

        Establece el contrato de persistencia que deben
        implementar los repositorios especializados
        mediante operaciones SQL.

        Args:
            objeto (T): objeto que se desea insertar
                o actualizar en la base de datos.
        """
        raise NotImplementedError

    @abstractmethod
    def obtener(self, clave: str) -> T | None:
        """Define la búsqued de un objeto mediante su clave.

        Establece el contrato para consultar un registro
        de la base de datos y recuperar el objeto
        correspondiente.

        Args:
            clave (str): Identificador único del objeto
                que se desea consultar.

        Returns:
            T | None: Objeto recuperado de la base de datos,
                o None si no existe un registro con esa clave.
        """

    @abstractmethod
    def todos(self) -> list[T]:
        """Define la recuperación de todos los objetos almacenados.

        Establece el contrato para consultar los registros
        de la tabla correspondiente y convertirlos
        en objetos del modelo.

        Returns:
            list[T]: Lista de objetos recuperados
                de la base de datos. Devuelve una lista
                vacía si no existen resgistros.
        """

    @abstractmethod
    def _mapear(self, fila: sqlite3.Row) -> T:
        """Define la conversión de una fila SQLite en un objeto.

        Establece el contrato para reconstruir objetos
        del modelo a partir de los valores almacenados
        en una fila de la base de datos.

        Args:
            fila (sqlite3.Row): File recuperada mediante
                una consulta SQL que contienen los datos
                necesarios para reconstruir el objeto.

        Returns:
            T: Objeto del modelo reconstruido a partir
                de los valores de la fila.
        """

class RepositorioVehiculo(Repositorio[Vehiculo]):
    """Administra la persistencia de vehículos en SQLite.

    Implementa las operaciones necesarias para guardar,
    actualizar, consultar y reconstruir vehículos almacenados
    en la tabla vehiculos de la base e datos.

    Permite trabajar con los subtipos Compacto, Suve y Van,
    utilizando una misma tabla y conservando su tipo concreto
    al recuperar los objetos.

    Hereda de Repositorio[Vehiculo] e implementa los métodos
    definidos por su interfaz abstracta.

    Attributes:
        _UPSERT (str): Sentencia SQL utilizada para insertar
            o actualizar los datos de un vehículo.
        _con (sqlite3.Connection): Conexión SQLite heredada
            de la clase base Repositorio.
    """

    _UPSERT = (
        "INSERT INTO vehiculos (clave, tipo, nombre, precio_base, atributo) "
        "VALUES (?, ?, ?, ?, ?) "
        "ON CONFLICT(clave) DO UPDATE SET nombre = excluded.nombre, "
        "precio_base = excluded.precio_base, atributo = excluded.atributo"
    )

    @staticmethod
    def _parametros(e: Vehiculo) -> tuple[str, str, str, float, int]:
        """Obtiene los valores de un vehículo para su almacenamiento.

        Extrae la clave, el tipo, el nombre, el precio base
        y el atributo específico del vehículo.

        Devuelve los datos en una tupla cuyo orden coincide
        con las columnas definidas en la sentencia _UPSERT.

        Utiliza valor_atributo() para obtener el valor
        correspondiente al subtipo concreto del vehículo.

        Args:
            e (Vehiculo): Vehículo del que se extraerán
                los datos para su persistencia.

        Returns:
            tuple[str, str, str, float, int]: Tupla con la
                clave, tipo, nombre, precio base y atributo
                específica del vehículo.
        """
        return (e.clave, e.tipo, e.nombre, e.precio_base, e.valor_atributo())

    def guardar(self, objeto: Vehiculo) -> None:
        """Inserta o actualiza un vehículo en SQLite.

        Utiliza una sentencia UPSERT para registrar un vehículo
        nuevo o actualizar sus datos cuando la clave ya existe.

        Ejecuta la operación dentro de una transacción para
        confirmar los cambios o revertirlos si ocurre un error.

        Args:
            objeto (Vehiculo): Vehículo que se desea guardar
                o actualizar en la base de datos.
        """
        # TODO E13: implementar `RepositorioVehiculo.guardar`
        #raise NotImplementedError
        with transaccion(self._con) as con:
            con.execute(self._UPSERT, self._parametros(objeto))

    def tiene_contratos(self, clave: str) -> bool:
        """Comprueba si el vehículo tiene contratos asociados."""
        return self._con.execute(
            "SELECT 1 FROM lineas WHERE vehiculo = ? LIMIT 1",
            (clave,)
        ).fetchone() is not None

    def eliminar(self, clave: str) -> None:
        """Elimina un vehículo existente dentro de una transacción."""
        with transaccion(self._con) as con:
            if con.execute(
                    "DELETE FROM vehiculos WHERE clave = ?",
                    (clave,)
            ).rowcount != 1:
                raise ValueError("Vehículo no encontrado")

    def guardar_varios(self, objetos: list[Vehiculo]) -> None:
        """Guarda varios vehículos mediante una operación SQL por lotes.

        Convierte los atributos de cada vehículo en parámetros
        SQL y realiza las inserciones o actualizaciones mediante
        executemany() dentro de una transacción.

        Args:
            objetos (list[Vehiculo]): Vehículos que se
                insertarán o actualizarán en la base de datos.
        """
        # TODO E13: implementar `RepositorioVehiculo.guardar_varios`
        #raise NotImplementedError
        with transaccion(self._con) as con:
            con.executemany(
                self._UPSERT,(self._parametros(vehiculo) for vehiculo in objetos),)

    def obtener(self, clave: str) -> Vehiculo | None:
        """Recupera un vehículo de SQLite mediante su clave.

        Realiza una consulta SQL para buscar un vehículo
        utilizando su identificador único.

        Si encuentra el registro, reconstruye el objeto
        mediante el método _mapear().

        Args:
            clave (str): Identificador único del vehículo
                que se desea recuperar.

        Returns:
            Vehiculo | None: Vehículo reconstruido desde
                SQLite, o None si no existe un registro
                con la clave proporcionada.
        """
        # TODO E13: implementar `RepositorioVehiculo.obtener`
        #raise NotImplementedError
        fila = self._con.execute("SELECT * FROM vehiculos WHERE clave = ?",(clave,),
                                 ).fetchone()
        if fila is None:
            return None

        return self._mapear(fila)

    def todos(self) -> list[Vehiculo]:
        """Recupera todos los vehículos almacenados en SQLite.

        Consulta los registros de la tabla vehiculos
        y reconstruye cada objeto utilizando _mapear().

        Returns:
            list[Vehiculo]: Lista de vehículos recuperados
                con sus subtipos correspondientes.
                Devuelve una lista vacía si no existen registros.
        """
        # TODO E13: implementar `RepositorioVehiculo.todos`
        #raise NotImplementedError
        filas = self._con.execute(
            "SELECT * FROM vehiculos"
        ).fetchall()

        return [self._mapear(fila) for fila in filas]

    def _mapear(self, fila: sqlite3.Row) -> Vehiculo:
        """Reconstruye polimórficamente un vehículo desde SQLite.

        Obtiene los valores almacenados en una fila
        y utiliza el método fábrica Vehiculo.crear()
        para construir el subtipo correspondiente.

        Conserva la clave original de vehículo
        y sus atributos registrados en la base de datos.

        Args:
            Vehiculo: Instancia reconstruida de Compacto,
                Suv o Van, según el tipo almacenado.
        """
        # TODO E13: implementar `RepositorioVehiculo._mapear`
        #raise NotImplementedError
        return Vehiculo.crear(prefijo=str(fila["tipo"]),
                              nombre=str(fila["nombre"]),
                              precio_base=float(fila["precio_base"]),
                              valor=int(fila["atributo"]),
                              clave=str(fila["clave"]),
                              )

class RepositorioConductor(Repositorio[Conductor]):
    """Administra la persistencia  de conductores mediante SQLite.

    Implementa las operaciones necesarias para guardar,
    consultar y recuperar conductores de la base de datos.

    Permite reconstruir los objetos Conductor conservando
    su clave, nombre, correo electrónico y nivel de descuento.

    Hereda de Repositorio[Conductor] y proporciona
    implementaciones concretas de sus métodos abstractos.
    """

    def guardar(self, objeto: Conductor) -> None:
        """Inserta o actualiza un conductor en SQLite.

        Ejecuta una secuencia UPSERT para registrar un conductor
        nuevo o actualizar sus datos cuando su clave ya existe.

        Almacena el nombre del nivel de descuento y utiliza
        una transacción para confirmar o revertir los cambios.

        Args:
            objeto (Conductor): Conductor que se desea guardar
                o actualizar en la base de datos.
        """
        # TODO E13: implementar `RepositorioConductor.guardar`
        #raise NotImplementedError
        sql = (
            "INSERT INTO conductores (clave, nombre, correo, nivel) "
            "VALUES (?, ?, ?, ?) "
            "ON CONFLICT(clave) DO UPDATE SET "
            "nombre = excluded.nombre, "
            "correo = excluded.correo, "
            "nivel = excluded.nivel"
        )

        parametros = (
            objeto.clave,
            objeto.nombre,
            objeto.correo,
            objeto.nivel.NOMBRE,
        )

        try:
            with transaccion(self._con) as con:
                con.execute(sql, parametros)

        except sqlite3.IntegrityError as error:
            if "conductores.correo" in str(error):
                raise ValueError(
                    "El correo electrónico ya se encuentra registrado."
                ) from error

            raise

    def tiene_contratos(self, clave: str) -> bool:
        """Comprueba si el conductor tiene contratos asociados."""
        return self._con.execute(
            "SELECT 1 FROM contratos WHERE conductor = ? LIMIT 1",
            (clave,)
        ).fetchone() is not None

    def eliminar(self, clave: str) -> None:
        """Elimina un conductor existente dentro de una transacción."""
        with transaccion(self._con) as con:
            if con.execute(
                    "DELETE FROM conductores WHERE clave = ?",
                    (clave,)
            ).rowcount != 1:
                raise ValueError("Conductor no encontrado")

    def obtener(self, clave: str) -> Conductor | None:
        """Recupera un conductor de SQLite mediante su clave.

        Ejecuta una consulta SQL para localizar un conductor
        utilizando su identificador único.

        Si encuentra el registro, reconstruye el objeto
        mediante el método _mapear().

        Args:
            clave (str): Identificador único del conductor
                que se desea recuperar.

        Returns:
            Conductor | None: Conductor reconstruido desde
            SQLite, o None si no existe un registro
            con la clave proporcionada.
        """
        # TODO E13: implementar `RepositorioConductor.obtener`
        #raise NotImplementedError
        fila = self._con.execute(
            "SELECT * FROM conductores WHERE clave = ?",
            (clave,),
        ).fetchone()

        if fila is None:
            return None

        return self._mapear(fila)

    def todos(self) -> list[Conductor]:
        """Recupera todos los conductores almacenados en SQLite.

        Consulta los registros de la tabla conductores
        y reconstruye cada objeto utilizando _mapear().

        Returns:
            list[Conductor]: Lista de conductores recuperados
                de la base de datos. Devuelve una lista vacía
                si no existen registros.
        """
        # TODO E13: implementar `RepositorioConductor.todos`
        #raise NotImplementedError
        filas = self._con.execute(
            "SELECT * FROM conductores"
        ).fetchall()

        return [self._mapear(fila) for fila in filas]

    def _mapear(self, fila: sqlite3.Row) -> Conductor:
        """Reconstruye un conductor a partir de una fila SQLite.

        Recupera los datos almacenados en la base de datos
        y convierte el nombre del nivel en su instancia
        correspondiente mediante Nivel.desde_nombre().

        Conserva la clave original del conductor.

        Args:
            fila (sqlite3.Row): Fila de SQLite que contiene
                la clave, nombre, correo y nivel del conductor.

        Returns:
            Conductor: Instancia reconstruida con sus datos
                y el nivel de descuento correspondiente.
        """
        # TODO E13: implementar `RepositorioConductor._mapear`
        #raise NotImplementedError
        nivel = Nivel.desde_nombre(str(fila["nivel"]))

        return Conductor(
            nombre=str(fila["nombre"]),
            correo=str(fila["correo"]),
            nivel=nivel,
            clave=str(fila["clave"]),
        )

class RepositorioContrato(Repositorio[Contrato]):
    """Administra la persistencia de contratos y sus líneas en SQLite.

    Implementa las operaciones necesarias para guardar,
    consultar y reconstruir contratos de renta de vehículos.

    Mantiene la relación de composición entre un contrato
    y sus líneas, alamacenando ambas mediante transacciones.

    Utiliza los repositorios de vehículos y conductores
    para recuperar los objetos relacionados con el contrato.

    Attributes:
        _con (sqlite3.Connection): Conexión con SQLite,
            heredada de la clase Repositorio.
        _repo_vehiculos (RepositorioVehiculo): Repositorio
            utilizado para recuperar vehículos.
        _repo_conductores (RepositorioConductor): Repositorio
            utilizado para recuperar conductores.
    """

    def __init__(
        self,
        con: sqlite3.Connection,
        repo_vehiculos: RepositorioVehiculo,
        repo_conductores: RepositorioConductor,
    ) -> None:
        """Inicializa el repositorio de contratos.

        Recibe una conexión SQLite y los repositorios necesarios
        para recuperar los vehículos y conductores asociados
        a los contratos almacenados.

        Args:
            con (sqlite3.Connection): Conexión active con SQLite.
            repo_vehiculos (RepositorioVehiculo): Repositorio
                encargado de recuperar vehículos.
            repo_conductores (RepositorioConductor): Repositorio
                encargado de recuperar conductores.
        """
        super().__init__(con)
        self._repo_vehiculos = repo_vehiculos
        self._repo_conductores = repo_conductores

    def guardar(self, objeto: Contrato) -> None:
        """Guarda o actualiza un contrato y sus líneas en SQLite.

        Inserta o actualiza los datos principales del contrato
        mediante UPSERT y reemplaza sus líneas de renta.

        Ejecuta todas las operaciones dentro de una única
        transacción para mantener la integridad de los datos.

        Args:
            objeto (Contrato): Contrato que se desea guardar,
                incluyendo sus líneas de renta.

        Raises:
            sqlite3.IntegrityError: Si se incumple una restricción
                de integridad de la base de datos.
        """
        # TODO E13: implementar `RepositorioContrato.guardar`
        #raise NotImplementedError
        sql = (
            "INSERT INTO contratos (clave, conductor, fecha, estado, alertada) "
            "VALUES (?, ?, ?, ?, ?) "
            "ON CONFLICT(clave) DO UPDATE SET "
            "conductor = excluded.conductor, "
            "fecha = excluded.fecha, "
            "estado = excluded.estado, "
            "alertada = excluded.alertada"
        )

        parametros = (
            objeto.clave,
            objeto.conductor.clave,
            objeto.fecha.isoformat(),
            objeto.estado,
            int(objeto._alertada),
        )

        with transaccion(self._con) as con:
            con.execute(sql, parametros)

            con.execute(
                "DELETE FROM lineas WHERE contrato = ?",
                (objeto.clave,),
            )

            con.executemany(
                "INSERT INTO lineas (contrato, vehiculo, dias) "
                "VALUES (?, ?, ?)",
                (
                (objeto.clave, linea.vehiculo.clave, linea.dias)
                    for linea in objeto.lineas
                ),
            )

    def obtener(self, clave: str) -> Contrato | None:
        """Recupera un contrato almacenado en SQLite mediante su clave.

        Ejecuta una consulta SQL para localizar el contrato
        correspondiente al identificador proporcionado.

        Si encuentra el registro, reconstruye el contrato,
        su conductor y sus líneas mediante _mapear().

        Args:
            clave (str): Identificador único del contrato
                que se desea recuperar.

        Returns:
            Contrato | None: Contrato reconstruido desde SQLite,
            o None si no existe un registro con esa clave.
        """
        # TODO E13: implementar `RepositorioContrato.obtener`
        #raise NotImplementedError
        fila = self._con.execute(
            "SELECT * FROM contratos WHERE clave = ?",
            (clave,),
        ).fetchone()

        if fila is None:
            return None

        return self._mapear(fila)

    def todos(self) -> list[Contrato]:
        """Recupera todos los contratos almacenados en SQLite.

        Consulta los registros de la tabla contratos
        y reconstruye cada objeto mediante _mapear(),
        incluyendo su conductor y líneas de renta.

        Returns:
            list[Contrato]: Lista de contratos reconstruidos.
                Devuelve una lista vacía si no existen registros.
        """
        # TODO E13: implementar `RepositorioContrato.todos`
        #raise NotImplementedError
        filas = self._con.execute(
            "SELECT * FROM contratos"
        ).fetchall()

        return [self._mapear(fila) for fila in filas]

    def _mapear(self, fila: sqlite3.Row) -> Contrato:
        """Reconstruye un contrato y sus líneas desde SQLite.

        Recupera el conductor asociado mediante su repositorio
        y contruye el contrato conservando su clave, fecha,
        estado e indicador de alerta.

        Consulta las líneas almacenadas y recontruye cada una
        mediante _restaurar_linea(), conservando la relación
        de composición con el contrato.

        Args:
            fila (sqlite3.Row): Fila SQLite que contiene
                los datos principales del contrato.

        Returns:
            Contrato: Contrato reconstruido con su conductor
                y todas sus líneas de renta.

        Raises:
            ValueError: Si no se encuentra el conductor
                o algún vehículo asociado al contrato.
        """
        # TODO E13: implementar `RepositorioContrato._mapear`
        #raise NotImplementedError
        conductor = self._repo_conductores.obtener(
            str(fila["conductor"])
        )

        if conductor is None:
            raise ValueError("No se encontró el conductor del contrato")

        contrato = Contrato(
            conductor=conductor,
            fecha=date.fromisoformat(str(fila["fecha"])),
            clave=str(fila["clave"]),
            estado=str(fila["estado"]),
            alertada=bool(fila["alertada"]),
        )

        filas_lineas = self._con.execute(
            "SELECT vehiculo, dias FROM lineas "
            "WHERE contrato = ? ORDER BY id",
            (contrato.clave,),
        ).fetchall()

        for fila_linea in filas_lineas:
            vehiculo = self._repo_vehiculos.obtener(
                str(fila_linea["vehiculo"])
            )

            if vehiculo is None:
                raise ValueError("No se encontró el vehículo de la línea")

            contrato._restaurar_linea(
                vehiculo,
                int(fila_linea["dias"])
            )

        return contrato
