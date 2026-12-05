"""Ventanas y presentación; todas las operaciones pasan por Controlador."""

from ast import literal_eval
from datetime import datetime
from pathlib import Path

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QColor, QIcon, QPixmap
from PySide6.QtWidgets import (
    QAbstractItemView,
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QDoubleSpinBox,
    QFileDialog,
    QFormLayout,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QSpinBox,
    QStackedWidget,
    QTableWidget,
    QTableWidgetItem,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from renta_vehiculos.app.controlador import ESTADOS, TIPOS, Controlador

TIPOS_VISUALES = {"CMP": "Compacto", "SUV": "SUV", "VAN": "Van"}
ESPECIFICACIONES = {
    "CMP": ("Cilindrada (cc)", "cc", 1400),
    "SUV": ("Número de plazas", "plazas", 5),
    "VAN": ("Capacidad de carga (kg)", "kg", 1200),
}


class Ventana(QMainWindow):
    """Panel de administración de flotilla, conductores y contratos."""

    def __init__(self, controlador: Controlador) -> None:
        """Construye las vistas e inicia el sondeo de eventos en el hilo Qt."""
        super().__init__()
        self.c = controlador
        self.setWindowTitle("Rueda Libre | Gestión de movilidad")
        ruta_icono = Path(__file__).with_name("assets") / "icono_renta.png"
        self.setWindowIcon(QIcon(str(ruta_icono)))
        self.resize(1280, 800)
        self.setMinimumSize(960, 620)
        root = QWidget()
        self.setCentralWidget(root)
        layout = QHBoxLayout(root)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        side = QFrame()
        side.setObjectName("sidebar")
        side.setFixedWidth(230)
        nav = QVBoxLayout(side)
        nav.setContentsMargins(20, 30, 20, 24)
        nav.setSpacing(12)
        logo = QLabel()
        logo.setObjectName("brandLogo")
        logo.setPixmap(
            QPixmap(str(ruta_icono)).scaled(
                56,
                56,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            )
        )
        nav.addWidget(logo)
        brand = QLabel("RUEDA / LIBRE")
        brand.setObjectName("brand")
        nav.addWidget(brand)
        sub = QLabel("GESTIÓN DE MOVILIDAD")
        sub.setObjectName("sideSub")
        nav.addWidget(sub)
        nav.addSpacing(32)
        self.stack = QStackedWidget()
        self.nav = []
        self.searches = {}
        for i, name in enumerate(
            ("Inicio", "Flotilla", "Conductores", "Contratos", "Reportes", "Eventos", "Respaldos")
        ):
            b = QPushButton(f"{i + 1:02d}   {name}")
            b.setObjectName("nav")
            b.setCheckable(True)
            b.clicked.connect(lambda checked=False, index=i: self.ir(index))
            nav.addWidget(b)
            self.nav.append(b)
        nav.addStretch()
        status = QLabel("●  Monitor habilitado")
        status.setObjectName("online")
        nav.addWidget(status)
        layout.addWidget(side)
        main = QWidget()
        body = QVBoxLayout(main)
        body.setContentsMargins(30, 25, 30, 20)
        body.setSpacing(18)
        top = QHBoxLayout()
        self.heading = QLabel()
        self.heading.setObjectName("heading")
        top.addWidget(self.heading)
        top.addStretch()
        refresh = QPushButton("Actualizar")
        refresh.setObjectName("secondary")
        refresh.clicked.connect(self.actualizar_manual)
        top.addWidget(refresh)
        body.addLayout(top)
        body.addWidget(self.stack, 1)
        layout.addWidget(main, 1)
        self.statusBar().showMessage("Rueda Libre  |  Operaciones en MXN")
        self.cards = []
        home, h = self.pagina(
            "Panorama de operaciones", "Consulta la actividad de la arrendadora en un solo lugar."
        )
        grid = QGridLayout()
        grid.setSpacing(14)
        for i, title in enumerate(("Vehículos registrados", "Conductores", "Contratos", "En curso")):
            card = QFrame()
            card.setObjectName("card")
            cl = QVBoxLayout(card)
            cl.setContentsMargins(20, 20, 20, 20)
            label = QLabel(title)
            label.setObjectName("muted")
            value = QLabel("—")
            value.setObjectName("metric")
            cl.addWidget(label)
            cl.addWidget(value)
            grid.addWidget(card, i // 2, i % 2)
            self.cards.append(value)
        h.addLayout(grid)
        h.addWidget(QLabel("Contratos recientes"))
        self.home_table = self.tabla(["Clave", "Conductor", "Estado", "Total (MXN)"])
        h.addWidget(self.home_table, 1)
        self.veh_table = self.coleccion(
            "Flotilla de vehículos",
            "Compactos, SUV y vans registrados.",
            ["Clave", "Tipo", "Vehículo", "Tarifa base (MXN)", "Especificación"],
            [
                ("+ Nuevo vehículo", self.alta_vehiculo),
                ("Editar", self.editar_vehiculo),
                ("Eliminar", self.eliminar_vehiculo),
            ],
        )
        self.con_table = self.coleccion(
            "Conductores",
            "Administra los datos y niveles de los conductores.",
            ["Clave", "Nombre", "Correo", "Nivel"],
            [
                ("+ Nuevo conductor", self.alta_conductor),
                ("Editar", self.editar_conductor),
                ("Eliminar", self.eliminar_conductor),
            ],
        )
        self.rent_table = self.coleccion(
            "Contratos de renta",
            "Abre contratos, agrega vehículos y gestiona sus estados.",
            ["Clave", "Conductor", "Fecha", "Estado", "Líneas", "Total (MXN)"],
            [
                ("+ Abrir contrato", self.abrir),
                ("Agregar línea", self.agregar),
                ("Cambiar estado", self.cambiar),
            ],
        )
        _, r = self.pagina("Indicadores de negocio", "Información calculada por el servicio de renta.")
        self.report_table = self.tabla(["Indicador", "Resultado"])
        r.addWidget(self.report_table, 1)
        _, e = self.pagina(
            "Registro de actividad",
            "Operaciones de la aplicación y revisiones del hilo monitor en tiempo real.",
        )
        row = QHBoxLayout()
        self.boton(row, "Revisar ahora", self.revisar)
        self.boton(row, "Limpiar vista", self.limpiar_eventos)
        row.addStretch()
        e.addLayout(row)
        self.estado_monitor = QLabel("Monitor activo · esperando primera revisión")
        self.estado_monitor.setObjectName("monitorStatus")
        self.estado_monitor.setWordWrap(True)
        e.addWidget(self.estado_monitor)
        self.log = QTextEdit()
        self.log.setReadOnly(True)
        self.log.document().setMaximumBlockCount(1000)
        e.addWidget(self.log, 1)
        _, b = self.pagina(
            "Respaldo de información",
            "Exporta los contratos mediante la operación existente del controlador.",
        )
        panel = QFrame()
        panel.setObjectName("card")
        p = QVBoxLayout(panel)
        p.setContentsMargins(24, 24, 24, 24)
        p.addWidget(QLabel("Respaldo de contratos (.pkl)"))
        desc = QLabel("Selecciona una ubicación para guardar el archivo generado por el servicio.")
        desc.setWordWrap(True)
        p.addWidget(desc)
        save = QPushButton("Generar respaldo")
        save.clicked.connect(self.respaldar)
        p.addWidget(save)
        b.addWidget(panel)
        b.addStretch()
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.sondear)
        self.timer.start(500)
        self.registrar_evento("SESIÓN", "Aplicación iniciada. Monitor de contratos activo.")
        self.ir(0)

    def pagina(self, title, subtitle):
        """Agrega una página con encabezado y descripción."""
        w = QWidget()
        layout = QVBoxLayout(w)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(14)
        t = QLabel(title)
        t.setObjectName("section")
        layout.addWidget(t)
        s = QLabel(subtitle)
        s.setObjectName("muted")
        s.setWordWrap(True)
        layout.addWidget(s)
        self.stack.addWidget(w)
        return (w, layout)

    def boton(self, layout, name, action):
        """Inserta un botón conectado a una acción de presentación."""
        b = QPushButton(name)
        b.clicked.connect(action)
        if name in ("Editar", "Limpiar vista"):
            b.setObjectName("secondary")
        elif name == "Eliminar":
            b.setObjectName("danger")
        layout.addWidget(b)
        return b

    def tabla(self, headers):
        """Crea una tabla de consulta no editable."""
        t = QTableWidget(0, len(headers))
        t.setHorizontalHeaderLabels(headers)
        t.setAlternatingRowColors(True)
        t.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        t.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        t.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        t.verticalHeader().hide()
        t.verticalHeader().setDefaultSectionSize(42)
        t.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        return t

    def coleccion(self, title, subtitle, headers, actions):
        """Construye una vista de colección con búsqueda local y acciones."""
        _, layout = self.pagina(title, subtitle)
        row = QHBoxLayout()
        search = QLineEdit()
        search.setPlaceholderText("Buscar en los registros…")
        row.addWidget(search, 1)
        for name, action in actions:
            self.boton(row, name, action)
        layout.addLayout(row)
        t = self.tabla(headers)
        layout.addWidget(t, 1)
        self.searches[t] = search
        search.textChanged.connect(lambda value: self.filtrar(t, value))
        search.editingFinished.connect(
            lambda: self.registrar_evento("BÚSQUEDA", f"{title}: filtro aplicado.")
        )
        return t

    def filtrar(self, table, value):
        """Filtra las filas visibles sin cambiar los datos."""
        for i in range(table.rowCount()):
            table.setRowHidden(
                i,
                not any(
                    value.casefold() in table.item(i, j).text().casefold() for j in range(table.columnCount())
                ),
            )

    def llenar(self, table, rows):
        """Presenta filas devueltas por el controlador."""
        table.setRowCount(len(rows))
        colors = {"ABIERTA": "#2563eb", "EN_CURSO": "#b45309", "CERRADA": "#15803d", "CANCELADA": "#b91c1c"}
        for i, row in enumerate(rows):
            for j, value in enumerate(row):
                item = QTableWidgetItem(str(value))
                table.setItem(i, j, item)
                if str(value) in colors:
                    item.setForeground(QColor(colors[str(value)]))
        search = self.searches.get(table)
        if search is not None:
            self.filtrar(table, search.text())

    def ir(self, index):
        """Selecciona una sección y refresca su información."""
        self.stack.setCurrentIndex(index)
        for i, b in enumerate(self.nav):
            b.setChecked(i == index)
        self.heading.setText(
            ("Panel general", "Flotilla", "Conductores", "Contratos", "Reportes", "Eventos", "Respaldos")[
                index
            ]
        )
        self.actualizar()
        self.registrar_evento("NAVEGACIÓN", f"Sección consultada: {self.heading.text()}.")

    def actualizar_manual(self):
        """Refresca los datos a solicitud del usuario y registra la acción."""
        self.actualizar()
        self.registrar_evento("CONSULTA", f"Datos actualizados: {self.heading.text()}.")

    def actualizar(self):
        """Consulta las colecciones y reportes sin acceder al servicio."""
        try:
            v, c, r = (self.c.vehiculos(), self.c.conductores(), self.c.contratos())
            for label, n in zip(
                self.cards,
                (len(v), len(c), len(r), sum(x["estado"] == "EN_CURSO" for x in r)),
                strict=True,
            ):
                label.setText(str(n))
            self.llenar(
                self.veh_table,
                [
                    [
                        x["clave"],
                        TIPOS_VISUALES.get(x["tipo"], x["tipo"]),
                        x["nombre"],
                        x["precio"],
                        f"{x['atributo']} {ESPECIFICACIONES[x['tipo']][1]}"
                        if x["tipo"] in ESPECIFICACIONES
                        else x["atributo"],
                    ]
                    for x in v
                ],
            )
            self.llenar(self.con_table, [[x[k] for k in ("clave", "nombre", "correo", "nivel")] for x in c])
            self.llenar(
                self.rent_table,
                [[x[k] for k in ("clave", "conductor", "fecha", "estado", "lineas", "total")] for x in r],
            )
            recent = sorted(r, key=lambda x: (x["fecha"], x["clave"]), reverse=True)[:8]
            self.llenar(
                self.home_table,
                [[x[k] for k in ("clave", "conductor", "estado", "total")] for x in recent],
            )
            reports = []
            for name, value in self.c.reportes().items():
                try:
                    parsed = literal_eval(value)
                except (ValueError, SyntaxError):
                    parsed = value
                if isinstance(parsed, dict):
                    reports.extend((f"{name} · {k}", str(val)) for k, val in parsed.items())
                elif isinstance(parsed, list):
                    reports.extend((f"{name} · {k}", str(val)) for k, val in parsed)
                else:
                    reports.append((name, value))
            self.llenar(self.report_table, reports)
        except Exception as exc:
            self.error(exc)

    def error(self, exc):
        """Muestra un error del controlador sin ocultarlo detrás de la ventana."""
        self.registrar_evento("ERROR", str(exc))
        QMessageBox.warning(self, "No se pudo completar la operación", str(exc))

    def ejecutar(self, action):
        """Ejecuta una operación y actualiza las vistas si tiene éxito."""
        try:
            result = action()
        except Exception as exc:
            self.error(exc)
            return
        self.actualizar()
        self.statusBar().showMessage(
            f"Operación completada{(' · ' + str(result) if result is not None else '')}", 8000
        )

    def formulario(self, title, fields, action=None):
        """Abre un diálogo modal y devuelve si fue aceptado."""
        d = QDialog(self)
        d.setWindowTitle(title)
        d.setMinimumWidth(450)
        layout = QVBoxLayout(d)
        f = QFormLayout()
        layout.addLayout(f)
        for label, w in fields:
            f.addRow(label, w)
        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.button(QDialogButtonBox.StandardButton.Ok).setText("Guardar")
        buttons.button(QDialogButtonBox.StandardButton.Cancel).setText("Cancelar")
        buttons.button(QDialogButtonBox.StandardButton.Cancel).setObjectName("secondary")

        def guardar():
            """Mantiene el diálogo abierto si el controlador rechaza los datos."""
            if action is not None:
                try:
                    action()
                except Exception as exc:
                    self.registrar_evento("ERROR", f"{title}: {exc}")
                    QMessageBox.warning(d, "No se pudo guardar", str(exc))
                    return
            d.accept()

        buttons.accepted.connect(guardar)
        buttons.rejected.connect(d.reject)
        layout.addWidget(buttons)
        accepted = d.exec() == QDialog.DialogCode.Accepted
        d.deleteLater()
        if accepted and action is not None:
            self.actualizar()
            self.sondear()
        elif not accepted:
            self.registrar_evento("FORMULARIO", f"{title}: cancelado por el usuario.")
        return accepted

    def combo(self, values):
        """Crea un selector de valores o identificadores del controlador."""
        c = QComboBox()
        for label, key in values:
            c.addItem(label, key)
        return c

    def seleccionado(self, tabla, entidad):
        """Devuelve la clave seleccionada o informa que falta seleccionarla."""
        i = tabla.currentRow()
        if i < 0 or tabla.isRowHidden(i) or not tabla.selectedItems():
            self.error(f"Selecciona {entidad} en la tabla.")
            return None
        return tabla.item(i, 0).text()

    def alta_vehiculo(self):
        """Abre el formulario de alta."""
        self.formulario_vehiculo()

    def editar_vehiculo(self):
        """Carga los datos del vehículo seleccionado."""
        clave = self.seleccionado(self.veh_table, "un vehículo")
        if clave:
            fila = next((x for x in self.c.vehiculos() if x["clave"] == clave), None)
            if fila:
                self.formulario_vehiculo(fila)

    def formulario_vehiculo(self, fila=None):
        """Captura datos de alta o edición sin duplicar validaciones."""
        tipo = self.combo([(TIPOS_VISUALES.get(k, v), k) for k, v in TIPOS.items()])
        nombre = QLineEdit()
        precio = QDoubleSpinBox()
        precio.setRange(0, 999999999)
        precio.setDecimals(2)
        precio.setPrefix("$ ")
        valor = QSpinBox()
        valor.setRange(-999999, 999999)
        etiqueta = QLabel()

        def especificacion(_indice=0):
            """Presenta la unidad del subtipo seleccionado."""
            texto, unidad, inicial = ESPECIFICACIONES[tipo.currentData()]
            etiqueta.setText(texto)
            valor.setSuffix(f" {unidad}")
            valor.setValue(inicial)

        tipo.currentIndexChanged.connect(especificacion)
        especificacion()
        if fila:
            tipo.setCurrentIndex(tipo.findData(fila["tipo"]))
            tipo.setEnabled(False)
            nombre.setText(fila["nombre"])
            precio.setValue(float(fila["precio"]))
            valor.setValue(int(fila["atributo"]))

        def guardar():
            """Envía los datos al caso de uso correspondiente."""
            if fila:
                return self.c.editar_vehiculo(fila["clave"], nombre.text(), precio.value(), valor.value())
            return self.c.alta_vehiculo(tipo.currentData(), nombre.text(), precio.value(), valor.value())

        self.formulario(
            "Editar vehículo" if fila else "Registrar nuevo vehículo",
            [
                ("Tipo de vehículo", tipo),
                ("Nombre del vehículo", nombre),
                ("Tarifa base (MXN)", precio),
                (etiqueta, valor),
            ],
            guardar,
        )

    def alta_conductor(self):
        """Abre el formulario de alta de conductor."""
        self.formulario_conductor()

    def editar_conductor(self):
        """Carga los datos del conductor seleccionado."""
        clave = self.seleccionado(self.con_table, "un conductor")
        if clave:
            fila = next((x for x in self.c.conductores() if x["clave"] == clave), None)
            if fila:
                self.formulario_conductor(fila)

    def formulario_conductor(self, fila=None):
        """Presenta datos de conductor para alta o edición."""
        nombre = QLineEdit()
        correo = QLineEdit()
        nivel = self.combo([(v, v) for v in ("BASICO", "PLATA", "ORO")])
        if fila:
            nombre.setText(fila["nombre"])
            correo.setText(fila["correo"])
            nivel.setCurrentIndex(nivel.findData(fila["nivel"]))

        def guardar():
            """Delega el alta o modificación al controlador."""
            if fila:
                return self.c.editar_conductor(
                    fila["clave"], nombre.text(), correo.text(), nivel.currentData()
                )
            return self.c.alta_conductor(nombre.text(), correo.text(), nivel.currentData())

        self.formulario(
            "Editar conductor" if fila else "Registrar conductor",
            [("Nombre", nombre), ("Correo", correo), ("Nivel", nivel)],
            guardar,
        )

    def confirmar_baja(self, tabla, entidad, action):
        """Solicita confirmación antes de eliminar un registro."""
        clave = self.seleccionado(tabla, entidad)
        if not clave:
            return
        if (
            QMessageBox.question(
                self,
                "Confirmar eliminación",
                f"¿Eliminar {clave}? Esta operación no se puede deshacer.",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.No,
            )
            == QMessageBox.StandardButton.Yes
        ):
            self.ejecutar(lambda: action(clave))
            self.sondear()
        else:
            self.registrar_evento("BAJA CANCELADA", f"El usuario conservó {clave}.")

    def eliminar_vehiculo(self):
        """Solicita la baja del vehículo seleccionado."""
        self.confirmar_baja(self.veh_table, "un vehículo", self.c.eliminar_vehiculo)

    def eliminar_conductor(self):
        """Solicita la baja del conductor seleccionado."""
        self.confirmar_baja(self.con_table, "un conductor", self.c.eliminar_conductor)

    def abrir(self):
        """Abre un contrato para un conductor existente."""
        try:
            c = self.combo([(f"{x['clave']} · {x['nombre']}", x["clave"]) for x in self.c.conductores()])
        except Exception as exc:
            self.error(exc)
            return
        if not c.count():
            self.error("Registra primero un conductor.")
            return
        self.formulario("Abrir contrato", [("Conductor", c)], lambda: self.c.abrir(c.currentData()))

    def contrato_seleccionado(self):
        """Obtiene la clave de la fila seleccionada."""
        i = self.rent_table.currentRow()
        if i < 0 or self.rent_table.isRowHidden(i):
            self.error("Selecciona un contrato en la tabla.")
            return None
        return self.rent_table.item(i, 0).text()

    def agregar(self):
        """Agrega una línea al contrato seleccionado."""
        clave = self.contrato_seleccionado()
        if not clave:
            return
        try:
            v = self.combo([(f"{x['clave']} · {x['nombre']}", x["clave"]) for x in self.c.vehiculos()])
        except Exception as exc:
            self.error(exc)
            return
        if not v.count():
            self.error("Registra primero un vehículo.")
            return
        dias = QSpinBox()
        dias.setRange(1, 99999)
        self.formulario(
            f"Agregar línea · {clave}",
            [("Vehículo", v), ("Días de renta", dias)],
            lambda: self.c.agregar(clave, v.currentData(), dias.value()),
        )

    def cambiar(self):
        """Delega la transición de estado al controlador."""
        clave = self.contrato_seleccionado()
        if not clave:
            return
        estado = self.combo([(v, v) for v in ESTADOS])
        self.formulario(
            f"Cambiar estado · {clave}",
            [("Nuevo estado", estado)],
            lambda: self.c.cambiar(clave, estado.currentData()),
        )

    def revisar(self):
        """Solicita una revisión inmediata de contratos."""

        def revision():
            """Registra el resultado de la revisión manual."""
            canceladas, alertas = self.c.revisar()
            self.registrar_evento("REVISIÓN MANUAL", f"{canceladas} cancelaciones; {alertas} alertas.")

        self.ejecutar(revision)
        self.sondear()

    def registrar_evento(self, categoria, detalle):
        """Añade texto legible al registro desde el hilo principal de Qt."""
        from html import escape

        colores = {
            "ALERTA": "#9A5800",
            "CANCELACION": "#B91C1C",
            "ERROR": "#B91C1C",
            "ALTA": "#166534",
            "EDICION": "#1D4ED8",
            "BAJA": "#B91C1C",
            "MONITOR": "#536e86",
            "REVISIÓN MANUAL": "#32668f",
        }
        color = colores.get(categoria, "#32668f")
        ahora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        self.log.append(
            f'<span style="color:#536e86">[{ahora}]</span> '
            f'<b style="color:{color}">{escape(categoria)}</b> · '
            f"{escape(detalle)}"
        )
        if categoria == "MONITOR":
            self.estado_monitor.setText(f"Última revisión automática: {ahora} · {detalle}")

    def limpiar_eventos(self):
        """Limpia exclusivamente la vista de eventos de esta sesión."""
        self.log.clear()
        self.registrar_evento("VISTA", "Registro visual limpiado.")

    def sondear(self):
        """Consume la cola del servicio sin actualizar Qt desde el monitor."""
        try:
            eventos = self.c.pendientes()
            refrescar = False
            for event in eventos:
                categoria, _, detalle = event.partition(": ")
                if categoria == "ALTA":
                    detalle = f"Registro creado: {detalle}."
                    refrescar = True
                elif categoria == "ESTADO":
                    clave, _, estado = detalle.partition(":")
                    detalle = f"Contrato {clave}: nuevo estado {estado}."
                elif categoria == "CANCELACION":
                    detalle = (
                        f"Contrato {detalle} cancelado automáticamente: "
                        "abierto sin líneas durante al menos un día."
                    )
                    refrescar = True
                elif categoria == "ALERTA":
                    detalle = (
                        f"Contrato {detalle} superó el plazo de supervisión establecido; continúa EN_CURSO."
                    )
                    refrescar = True
                self.registrar_evento(categoria, detalle)
            if refrescar:
                self.actualizar()
        except Exception as exc:
            self.timer.stop()
            self.estado_monitor.setText("Error de sondeo: recepción de eventos detenida.")
            self.error(exc)

    def respaldar(self):
        """Permite seleccionar la ruta del respaldo y delega su creación."""
        ruta, _ = QFileDialog.getSaveFileName(
            self,
            "Guardar respaldo",
            f"contratos_{datetime.now():%Y%m%d_%H%M%S}.pkl",
            "Archivos pickle (*.pkl)",
        )
        if ruta:
            self.ejecutar(lambda: self.c.respaldar(str(Path(ruta).with_suffix(".pkl"))))

    def detener(self):
        """Detiene el temporizador de presentación antes de cerrar el controlador."""
        self.timer.stop()

    def closeEvent(self, event):
        """Detiene el sondeo al cerrar la ventana."""
        self.detener()
        super().closeEvent(event)
