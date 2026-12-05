"""E13. Persistencia SQLite y administración de transacciones.

Este módulo proporciona los mecanismos necesarios para
establecer conexiones con base de datos SQLite y
administrar operaciones mediante transacciones.

Define el esquema relacional del sistema de renta de
vehículos, incluyendo las tablas de vehículos, conductores,
contratos y líneas de renta.

La tabla de líneas representa la relación de composición
entre un contrato y sus líneas, utilizando claves foráneas
y restricciones de integridad referencial.

Conceptos aplicdos:
    - Persistencia de datos mediante sqlite3.
    - Lenguaje SQL y definición de esquemas DDL.
    - Llaves primarias y foráneas.
    - Integridad referencial y restricciones CHECK.
    - Transacciones y propiedades de atomicidad.
    - Administradores de contexto mediante contextmanager.
    - Manejo de excepciones y liberación de recursos.

Referencias:
    p21_contexto1.py: Administradores de contexto.
    p22_contexto2.py: Decorador contextmanager.
    p23_contexto3.py: Adquisición y liberación de recursos.
    Documentación de sqlite3: row_factory, PRAGMA,
        executemany e INSERT ON CONFLICT.
"""

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager

DDL = """
CREATE TABLE IF NOT EXISTS vehiculos (
    clave        TEXT PRIMARY KEY CHECK (length(clave) = 8),
    tipo         TEXT NOT NULL CHECK (tipo IN ('CMP', 'SUV', 'VAN')),
    nombre       TEXT NOT NULL CHECK (length(trim(nombre)) > 0),
    precio_base  REAL NOT NULL CHECK (precio_base > 0),
    atributo     INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS conductores (
    clave   TEXT PRIMARY KEY CHECK (length(clave) = 8),
    nombre  TEXT NOT NULL,
    correo  TEXT NOT NULL UNIQUE,
    nivel   TEXT NOT NULL CHECK (nivel IN ('BASICO', 'PLATA', 'ORO'))
);
CREATE TABLE IF NOT EXISTS contratos (
    clave     TEXT PRIMARY KEY CHECK (length(clave) = 8),
    conductor   TEXT NOT NULL REFERENCES conductores(clave),
    fecha     TEXT NOT NULL,
    estado    TEXT NOT NULL
              CHECK (estado IN ('ABIERTA', 'EN_CURSO', 'CERRADA', 'CANCELADA')),
    alertada  INTEGER NOT NULL DEFAULT 0 CHECK (alertada IN (0, 1))
);
CREATE TABLE IF NOT EXISTS lineas (
    id INTEGER PRIMARY KEY,
    contrato TEXT NOT NULL,
    vehiculo TEXT NOT NULL,
    dias INTEGER NOT NULL CHECK (dias  >= 1),
    FOREIGN KEY (contrato)
        REFERENCES contratos(clave)
        ON DELETE CASCADE,
    FOREIGN KEY (vehiculo)
        REFERENCES vehiculos(clave)

        ON DELETE RESTRICT
    );
"""

def abrir(ruta: str) -> sqlite3.Connection:
    """Abre y configura una conexión con una base de datos SQLite.

    Establece la conexión con la ruta indicada, habilita
    las restricciones de llaves foráneas y configura
    sqlite3.Row para acceder a las columnas por nombre.

    Ejecuta el esquema DDL para crear las tablas necesarias
    cuando todavía no existen.

    Args:
        ruta (str): Ruta del archivo de base de datos SQLite.
            puede ser ":memory:" para utilizar una base
            de datos temporal en memoria.
    Returns:
        sqlite3.Connection: Conexión configurada y preparada
            para realizar operaciones SQL.

    Raises:
        sqlite3.Error: Si ocurre un error al establecer
            la conexión o al crear el esquema.
    """
    # TODO E13: implementar `abrir`
    #raise NotImplementedError
    con = sqlite3.connect(ruta, check_same_thread=False)

    try:
        con.execute("PRAGMA foreign_keys = ON")
        con.row_factory = sqlite3.Row
        con.executescript(DDL)
    except sqlite3.Error:
        con.close()
        raise

    return con

@contextmanager
def transaccion(con: sqlite3.Connection) -> Iterator[sqlite3.Connection]:
    """Administra una transacción de base de datos SQLite.

    Utiliza un administrador de contexto para agrupar
    operaciones SQL dentro de una unidad de trabajo.

    Entrega la conexión mediante yield y confirma los
    cambios con commit() cuando las operaciones terminan
    correctamente.

    Si ocurre una excepción, revierte los cambios
    pendientes mediante rollback() y propaga el error.

    Args:
        con (sqlite3.Connection): Conexión SQLite sobre
            la que se ejecutarán las operaciones SQL.

    Yields:
        sqlite3.Connection: Conexión utilizada para
            realizar las operaciones de la transacción.

    Raises:
        Exception: Propaga cualquier excepción ocurrida
            durante las operaciones del bloque.
    """
    # TODO E13: implementar `transaccion`
    #raise NotImplementedError
    try:
        yield con
        con.commit()
    except Exception:
        con.rollback()
        raise
