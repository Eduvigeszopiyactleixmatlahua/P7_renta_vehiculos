"""Punto de entrada de la interfaz de escritorio."""

import argparse
import sys
from datetime import date
from pathlib import Path

from PySide6.QtWidgets import QApplication, QMessageBox

from renta_vehiculos.app.controlador import crear_controlador, reloj_demo

from .ventana import Ventana


def main() -> int:
    """Inicia Qt y mantiene el controlador activo hasta cerrar la ventana."""
    parser = argparse.ArgumentParser(description="Rueda Libre | Gestión de rentas")
    parser.add_argument("--bd", default="datos.db")
    parser.add_argument("--demo", action="store_true")
    parser.add_argument(
        "--demo-alerta",
        action="store_true",
        help="Simula una fecha futura para demostrar las alertas del monitor.",
    )
    args = parser.parse_args()

    app = QApplication([sys.argv[0]])
    app.setStyle("Fusion")
    app.setStyleSheet(Path(__file__).with_name("estilo.qss").read_text(encoding="utf-8"))

    try:
        with crear_controlador(
                args.bd,
                demo=args.demo,
                reloj=reloj_demo if args.demo_alerta else date.today,
        ) as controlador:
            ventana = Ventana(controlador)
            ventana.show()
            try:
                return app.exec()
            finally:
                ventana.detener()
    except Exception as exc:
        QMessageBox.critical(None, "No se pudo iniciar Rueda Libre", str(exc))
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
