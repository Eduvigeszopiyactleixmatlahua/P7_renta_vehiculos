"""``python -m renta_vehiculos.app [ruta.db]``: crea/actualiza la base de demostración."""

import sys

from ..servicio.servicio import ServicioFlotilla
from .controlador import Controlador, poblar_demo


def main() -> None:
    """Genera los datos de demostración y muestra los reportes en consola.

    Utiliza la ruta de la base de datos recibida como argumento o
    datos.db por defecto. Gestiona el ciclo de vida del servicio
    mediante un administrador de contexto.
    """
    ruta = sys.argv[1] if len(sys.argv) > 1 else "datos.db"
    with ServicioFlotilla(ruta) as servicio:
        poblar_demo(servicio)
        c = Controlador(servicio)
        print(
            f"{len(c.vehiculos())} vehiculos, {len(c.conductores())} conductores, "
            f"{len(c.contratos())} contratos en {ruta}"
        )
        for nombre, valor in c.reportes().items():
            print(f"{nombre}: {valor}")


if __name__ == "__main__":
    main()
