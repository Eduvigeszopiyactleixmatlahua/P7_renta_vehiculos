"""Renta de vehículos — miniproyecto de Tecnologías de Programación (TecNM, IT Orizaba).

Paquetes: modelo, funcional, eventos, concurrencia, persistencia, servicio, app, ui.
Dependencias permitidas: ui → app → servicio → {modelo, funcional, eventos,
concurrencia, persistencia}; persistencia → modelo; modelo no depende de nadie.
"""

PROYECTO = "Renta de vehículos"


def info() -> dict[str, str]:
    """Devuelve la información general del proyecto.

    Returns:
        dict[str, str]: Diccionario que contiene el nombre del proyecto,
        su versión y el lenguaje utilizado."""
    # TODO E01: implementar `info`
    #Verificar claves que debe contener
    return {
        "proyecto": PROYECTO,
        "version": "0.1.0",
        "lenguaje": "Python 3.13"
    }
    #raise NotImplementedError
