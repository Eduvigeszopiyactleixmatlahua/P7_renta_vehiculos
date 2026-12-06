
"""E03. Identidad de los objetos: claves ``PPP-0000``.

Referencias: construccion03.py (contador como atributo de clase),
construccion09.py (@classmethod / @staticmethod), thread07.py (sincronización).
"""

import threading
from typing import ClassVar


class Clave:
    """Gestiona la generación, validación y registro de claves únicas.
    Las claves utilizan tres letras mayúsculas, un guion
    y cuatro dígitos numéricos, por ejemplo, VEH-0001.
    """

    _contadores: ClassVar[dict[str, int]] = {}
    _candado: ClassVar[threading.Lock] = threading.Lock()

    @staticmethod
    def es_valida(texto: str) -> bool:
        """Verifica que una clave tenga el formato establecido.
        Args:
            texto (str): clave que se desea validar.
        Returns:
            bool: True si la clave tiene tres letras mayúsculas,
            un guion y cuatro dígitos; False en caso contrario.
        """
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
        """Genera una clave consecutiva a partir de un prefijo.

        Args:
            prefijo (str): Tres letras mayúsculas que identifican
                el tipo de objeto.

        Returns:
            str: Clave generada con el formato PPP-0000.

        Raises:
            ValueError: Si el prefijo no tiene tres letras
                mayúsculas o se agotan las 9999 claves disponibles.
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
        """Registra una clave existente para evitar repetir su número.
        Args:
            clave (str): Clave existente con el formato PPP-0000.
        Raises:
            ValueError: si la clave no cumple con el formato establecido."""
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
        """Reinicia los contadores de claves almacenados en la clase.
        Elimina los contadores de todos los prefijos para permitir
        que las pruebas comiencen con una numeración inicial."""

        with cls._candado:
            cls._contadores.clear()
