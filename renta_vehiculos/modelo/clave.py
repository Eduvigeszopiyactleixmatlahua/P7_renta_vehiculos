
"""E03. Identidad de los objetos: claves ``PPP-0000``.

Referencias: construccion03.py (contador como atributo de clase),
construccion09.py (@classmethod / @staticmethod), thread07.py (sincronización).
"""

import threading
from typing import ClassVar


class Clave:
    """Generador y validador de claves con prefijo de 3 letras y 4 dígitos."""

    _contadores: ClassVar[dict[str, int]] = {}
    _candado: ClassVar[threading.Lock] = threading.Lock()

    @staticmethod
    def es_valida(texto: str) -> bool:
        """``True`` si ``texto`` tiene la forma ``ABC-0001``."""
        # TODO E03: implementar `Clave.es_valida`
        #raise NotImplementedError
        return (
            len(texto) == 8
            and texto[:3].isascii()
            and texto[:3].isalpha()
            and texto[:3].isupper()
            and texto[3] == "-"
            and texto[4:].isascii()
            and texto[4:].isdigit()
        )

    @classmethod
    def siguiente(cls, prefijo: str) -> str:
        """Devuelve la siguiente clave del prefijo; segura entre hilos.

        Raises:
            ValueError: si el prefijo no son 3 letras mayúsculas.
        """
        # TODO E03: implementar `Clave.siguiente`
        #raise NotImplementedError
        if not (
            len(prefijo) == 3
            and prefijo.isascii()
            and prefijo.isalpha()
            and prefijo.isupper()
        ):
            raise ValueError("El prefijo debe tener 3 letras mayúsculas")

        with cls._candado:
            numero = cls._contadores.get(prefijo, 0) + 1

            if numero > 9999:
                raise  ValueError("Se agotaron las claves del prefijo")

            cls._contadores[prefijo] = numero

        return f"{prefijo}-{numero:04d}"

    @classmethod
    def registrar(cls, clave: str) -> None:
        """Informa una clave existente (p. ej. leída de SQLite) para no repetirla."""
        # TODO E03: implementar `Clave.registrar`
        #raise NotImplementedError
        if not cls.es_valida(clave):
            raise ValueError("La clave no tiene el formato ABC-0001")

        prefijo = clave[:3]
        numero = int(clave[4:])

        with cls._candado:
            cls._contadores[prefijo] = max(cls._contadores.get(prefijo, 0), numero)

    @classmethod
    def reiniciar(cls) -> None:
        """Reinicia todos los contadores (uso en pruebas)."""

        with cls._candado:
            cls._contadores.clear()
