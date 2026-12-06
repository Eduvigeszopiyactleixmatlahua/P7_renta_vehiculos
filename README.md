# Renta de vehículos — RUEDA LIBRE

Miniproyecto individual de 4 semanas · Tecnologías de Programación · Maestría en Sistemas Computacionales · TecNM, Instituto Tecnológico de Orizaba.

## Dominio

RUEDA LIBRE es un sistema de gestión de renta de vehículos desarrollado en Python 3.13. Permite administrar una flotilla de vehículos compactos, SUV y vans, registrar conductores, editar y eliminar vehículos y conductores sin contratos asociados, gestionar contratos, calcular tarifas y descuentos, y vigilar contratos mediante un monitor periódico. Su diseño se fundamenta en los siete elementos del modelo de objetos de Grady Booch.

| Elemento       | Concreción                                         |
|----------------|----------------------------------------------------|
| Contrato raíz  | `Tarifable`                                        |
| Base abstracta | `Vehiculo`                                         |
| Subtipos       | `Compacto` [CMP], `Suv` [SUV], `Van` [VAN]         |
| Capacidades    | `ConSeguro`, `ConGps`                              |
| Actor          | `Conductor` [CON] con niveles BASICO / PLATA / ORO |
| Transacción    | `Contrato` [CTR] con `Contrato.Linea` anidada      |
| Catálogo       | `Flotilla`                                         |
| Fachada        | `ServicioFlotilla` (plazo: 7 días)                 |

## Instrucciones

### Requisitos

- Python 3.13.
- Git.
- PySide6 para la interfaz de escritorio.
- Entorno de desarrollo utilizado: IntelliJ IDEA 2026.2.1 (opcional para ejecutar la aplicación).

### Instalación y ejecución

Desde PowerShell, en la raíz del proyecto:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pip check
```

Si `.venv` ya existe, no es necesario volver a crearlo. PySide6 está declarado como dependencia en `pyproject.toml` y se instala automáticamente con `pip install -e ".[dev]"`.

Generar la base de demostración (seis vehículos, tres conductores y cuatro contratos, uno por estado):

```powershell
.\.venv\Scripts\python.exe -m renta_vehiculos.app datos.db
```

Ejecutar la interfaz de escritorio con `datos.db`:

```powershell
.\.venv\Scripts\python.exe -m renta_vehiculos.ui.escritorio
```

Para pruebas funcionales independientes:

```powershell
.\.venv\Scripts\python.exe -m renta_vehiculos.ui.escritorio --bd datos_escritorio_prueba.db --demo
```

### Demostración del monitor

Para comprobar las alertas automáticas del monitor con un reloj simulado y una base de datos independiente:

```powershell
.\.venv\Scripts\python.exe -m renta_vehiculos.ui.escritorio --bd datos_alerta_prueba.db --demo --demo-alerta
```

Esta opción permite comprobar el comportamiento del monitor sin modificar el reloj del sistema ni la base de datos principal.

### Pruebas de aceptación y calidad

```powershell
.\.venv\Scripts\python.exe -m pytest pruebas_modelo.py -v
.\.venv\Scripts\python.exe -m ruff check .
.\.venv\Scripts\python.exe -m mypy --strict
```

El 05/12/2026 se ejecutaron las comprobaciones finales del proyecto utilizando Python 3.13.15. Las 14 pruebas de aceptación fueron aprobadas en 0.39 segundos. Ruff finalizó sin errores (`All checks passed!`) y Mypy en modo estricto verificó 23 archivos fuente sin incidencias (`Success: no issues found in 23 source files`). Mypy utiliza la configuración definida en `pyproject.toml`, que excluye el paquete `ui`.

### Documentación técnica

```powershell
.\.venv\Scripts\python.exe -m pip install pdoc
.\.venv\Scripts\python.exe -m pdoc renta_vehiculos -o docs
```

[Consultar documentación técnica del proyecto](docs/index.html)

## Video de demostración (OBLIGATORIO)

Enlace: **https://drive.google.com/file/d/1MulE9_2LPOD8qVyRQDS_DU15GGKK-n8b/view?usp=sharing**

## Justificación de la tecnología de UI

Se eligió **PySide6 (Qt for Python)** para la interfaz de escritorio RUEDA LIBRE, debido a sus componentes gráficos, tablas, formularios y posibilidad de personalizar la presentación mediante QSS. La interfaz utiliza una paleta azul pastel y un icono de automóvil con llave.

La ventana principal permite consultar el panel general, administrar la flotilla y los conductores, gestionar contratos, consultar reportes, visualizar eventos y generar respaldos. La UI accede a los casos de uso mediante `app.controlador`, sin ejecutar SQL ni importar directamente `ServicioFlotilla`.

La función `crear_controlador()` administra el ciclo de vida del servicio, la carga opcional de datos de demostración, la suscripción de `OyenteCola` y el inicio automático del monitor. El monitor ejecuta `revisar()` cada cinco segundos por defecto en un hilo independiente; las notificaciones se recuperan mediante `Controlador.pendientes()` y un `QTimer` de 500 ms en el hilo gráfico. El monitor no modifica directamente los widgets. Al cerrar la aplicación se detiene el temporizador y se finaliza el contexto del servicio.

FastAPI, HTML, CSS y JavaScript corresponden a la interfaz web anterior; no son necesarios para ejecutar PySide6.

## Decisiones de diseño

### Modularidad y separación de responsabilidades

La solución separa las reglas del dominio, los casos de uso, el acceso a datos y la interfaz. Estructura general:

```text
P7_renta_vehiculos/
├── renta_vehiculos/
│   ├── modelo/          # Vehículos, capacidades, niveles, contratos y flotilla
│   ├── funcional/       # Reglas invocables y combinadores
│   ├── eventos/         # Oyentes y comunicación de notificaciones
│   ├── concurrencia/    # Tarea periódica e infraestructura de hilos
│   ├── persistencia/    # Conexión, esquema, repositorios y respaldos
│   ├── servicio/        # ServicioFlotilla y monitor del dominio
│   ├── app/             # Controlador y preparación de datos
│   └── ui/
│       └── escritorio/  # PySide6, estilo QSS e icono
├── diagramas/           # Diagramas UML
├── imagenes/            # Capturas de la interfaz de escritorio
├── pruebas_modelo.py   # Pruebas proporcionadas para el proyecto
├── pyproject.toml       # Configuración del paquete y herramientas
├── BITACORA_IA.md       # Registro del uso crítico de IA
└── README.md
```

**Regla de dependencias:** el paquete `modelo` no depende de la interfaz; el acceso SQL se concentra en `persistencia`; `servicio` coordina los casos de uso; `app.controlador` actúa como punto de acceso para la UI. La interfaz debe operar únicamente a través del controlador, sin importar `ServicioFlotilla` ni ejecutar SQL directamente. La interfaz de escritorio utiliza `Controlador` y `crear_controlador()` para respetar esta separación.

### Modelo de objetos de Booch

La implementación se organiza alrededor de los principios estudiados en *Object-Oriented Analysis and Design with Applications* de Grady Booch:

| Elemento       | Aplicación en el sistema                                                            |
|----------------|-------------------------------------------------------------------------------------|
| Abstracción    | `Tarifable` define el contrato de cotización; `Vehiculo` es una base abstracta.     |
| Encapsulación  | Propiedades con validación, atributos protegidos/privados y vistas de solo lectura. |
| Modularidad    | Responsabilidades distribuidas en paquetes independientes.                          |
| Jerarquía      | Especialización de `Vehiculo`, niveles de conductor y capacidades reutilizables.    |
| Tipificación   | Anotaciones de tipos y despacho polimórfico de métodos.                             |
| Concurrencia   | Generación de claves protegida y monitor cooperativo en un hilo.                    |
| Persistencia   | Repositorios SQLite y recuperación de objetos según su subtipo.                     |

Además, se utiliza **composición** cuando un contrato crea y posee sus líneas, y **agregación** cuando la flotilla administra referencias a vehículos existentes.

### Herencia múltiple y MRO

Las capacidades `ConSeguro` y `ConGps` se implementan
mediante mixins que permiten reutilizar comportamientos
sin duplicar código.

La jerarquía de vehículos se define de la siguiente manera:

| Subtipo    | Clases base                       | Capacidad    |
|------------|-----------------------------------|--------------|
| `Compacto` | `ConSeguro`, `Vehiculo`           | Seguro       |
| `Suv`      | `ConGps`, `Vehiculo`              | GPS          |
| `Van`      | `ConSeguro`, `ConGps`, `Vehiculo` | Seguro y GPS |

Python utiliza el algoritmo de linealización C3 para
determinar el orden de resolución de métodos
(Method Resolution Order, MRO).

El MRO de las clases implementadas es:

- **Compacto:** Compacto → ConSeguro → Capacidad →
  Vehiculo → Tarifable → ABC → object.

- **Suv:** Suv → ConGps → Capacidad →
  Vehiculo → Tarifable → ABC → object.

- **Van:** Van → ConSeguro → ConGps → Capacidad →
  Vehiculo → Tarifable → ABC → object.

#### Resolución de la colisión de métodos

Las capacidades `ConSeguro` y `ConGps` implementan
el método `recargo()`.

La clase `Van` sobrescribe este método para resolver
explícitamente la coincidencia entre las capacidades,
sumando el 12 % correspondiente al seguro y el 3 %
correspondiente al GPS.

El recargo total de una Van es del 15 %.

El método `etiquetas()` utiliza llamadas cooperativas
a `super()`, respetando el MRO y acumulando las
etiquetas de las capacidades heredadas.

Este diseño representa el elemento de jerarquía del
modelo de objetos de Booch y permite reutilizar
comportamientos mediante herencia múltiple.

El orden de resolución puede comprobarse mediante el atributo especial `__mro__` de cada clase:

```powershell
.\.venv\Scripts\python.exe -c "from renta_vehiculos.modelo.elemento import Compacto, Suv, Van; print(Compacto.__mro__); print(Suv.__mro__); print(Van.__mro__)"
```

### Singleton en los niveles

Las clases de nivel representan **BASICO**, **PLATA** y **ORO**. Se emplea `__new__` para reutilizar una instancia por clase de nivel, evitando crear objetos equivalentes innecesarios. El descuento se obtiene polimórficamente a través del nivel asociado al conductor.

### Identidad y claves

Las claves siguen el formato `PPP-0000`: tres letras mayúsculas, un guion y cuatro dígitos. Los prefijos de vehículos son `CMP`, `SUV` y `VAN`. El generador mantiene contadores por prefijo y protege su actualización con `threading.Lock` para evitar duplicados durante operaciones concurrentes.

### Persistencia y respaldos

La base relacional se administra con el módulo estándar `sqlite3`, sin ORM. Contiene las tablas `vehiculos`, `conductores`, `contratos` y `lineas`.

Los repositorios encapsulan las consultas SQL y la traducción entre filas y objetos de dominio. La reconstrucción utiliza el campo `tipo` para crear el subtipo correcto (`Compacto`, `Suv` o `Van`), y recupera las líneas que integran cada contrato. Las operaciones agrupadas emplean transacciones, de modo que un error provoca `rollback` y no deja datos guardados parcialmente.

El respaldo con `pickle` contempla el estado serializable de los objetos. Los candados (`Lock`), que no deben serializarse como parte del respaldo, se excluyen mediante `__getstate__` y se reconstruyen mediante `__setstate__`.

El archivo **`datos.db`** está previsto como base de datos para la entrega, con datos de demostración de **6 vehículos, 3 conductores y contratos en los 4 estados**. El mecanismo de generación de estos datos ya fue comprobado durante el desarrollo.

### Concurrencia y monitor

`ServicioFlotilla.Monitor` es una clase anidada que hereda de `TareaPeriodica`, basada en `threading.Thread`. Ejecuta periódicamente el método `revisar()` del servicio en un hilo independiente.

Las reglas implementadas son:

- Un contrato **ABIERTA** sin líneas, con antigüedad de al menos un día, pasa a **CANCELADA** y genera el evento `CANCELACION`.
- Un contrato **EN_CURSO** con antigüedad superior a siete días genera el evento `ALERTA` una sola vez; el indicador `_alertada` se guarda en SQLite.
- Se utiliza un reloj inyectable (`Callable[[], date]`) para simular fechas durante las pruebas sin modificar el reloj del sistema.

El servicio utiliza `threading.Lock` para sincronizar las operaciones compartidas. `TareaPeriodica` emplea `threading.Event` para la detención cooperativa.

#### Inicio automático

La función `crear_controlador()` de `app/controlador.py`, decorada con `@contextmanager`, abre el servicio, carga opcionalmente los datos de demostración, construye el controlador y suscribe `OyenteCola`. Después inicia el monitor:

```python
servicio.iniciar_monitor(periodo)
```

El parámetro `periodo` tiene un valor predeterminado de **5 segundos**. El punto de entrada `ui/escritorio/__main__.py` utiliza el administrador de contexto durante el ciclo de vida de la aplicación, por lo que el monitor se inicia automáticamente al abrir la ventana.

#### Comunicación de eventos

El patrón Observer permite que el servicio notifique acontecimientos a los oyentes registrados. `OyenteCola` almacena los eventos pendientes, que el controlador recupera mediante `pendientes()`. En PySide6, un `QTimer` consulta `Controlador.pendientes()` cada **500 milisegundos** desde el hilo gráfico. El panel Eventos presenta las altas, ediciones, bajas, errores y revisiones del monitor con su descripción y fecha/hora.

El periodo de revisión del monitor y el intervalo de consulta de la interfaz son independientes.

#### Detención cooperativa

Al finalizar el contexto, `ServicioFlotilla.__exit__()` solicita la detención del monitor y cierra la conexión SQLite.

Durante las pruebas se comprobó que el hilo `monitor` estaba activo dentro del contexto y que, al salir, únicamente permanecía `MainThread`. La captura del panel Eventos muestra las revisiones automáticas del monitor en la interfaz de escritorio.

### Gestión de registros e integridad

La edición y eliminación de vehículos y conductores se realizan mediante `Controlador`, `ServicioFlotilla` y los repositorios correspondientes. Se conserva la clave al editar y se rechazan las modificaciones y eliminaciones de registros asociados a contratos para proteger el historial. Los contratos mantienen su ciclo de vida; no se eliminan físicamente desde la interfaz. La actualización de tablas vuelve a consultar los registros mediante el controlador.

### Diagramas UML

Los diagramas se generaron mediante PlantUML y representan la estructura, las dependencias y el comportamiento del sistema RUEDA LIBRE.

#### Diagrama de clases actualizado

El diagrama se basa en el esqueleto del profesor, complementado mediante ingeniería inversa y revisión manual de las relaciones UML. Incluye el dominio, los repositorios, el servicio, el controlador, los eventos, la concurrencia y la interfaz PySide6.

![Diagrama de clases actualizado de Rueda Libre](diagramas/Cambios/diagrama_de_clases_actualizado.svg)

[Ver diagrama de clases en tamaño completo](diagramas/Cambios/diagrama_de_clases_actualizado.svg)

#### Diagrama de paquetes

Representa la organización modular del sistema y las dependencias entre los paquetes, destacando la separación de responsabilidades entre la interfaz, el controlador, el servicio, el modelo y la persistencia.

![Diagrama de paquetes de Rueda Libre](diagramas/Cambios/paquetes_RuedaLibre_actualizado-paquetes.png)

[Ver diagrama de paquetes en tamaño completo](diagramas/Cambios/paquetes_RuedaLibre_actualizado-paquetes.png)

#### Diagrama de estados

Representa el ciclo de vida del contrato, las transiciones permitidas entre ABIERTA, EN_CURSO, CERRADA y CANCELADA, y las reglas automáticas del monitor.

![Diagrama de estados del contrato](diagramas/Cambios/estados_RuedaLibre.png)

[Ver diagrama de estados en tamaño completo](diagramas/Cambios/estados_RuedaLibre.png)

## Decisiones deducidas (pensamiento crítico)

### Tarifas: hipótesis y procedimiento

La hipótesis es que la tarifa es proporcional al precio base y los días, que el factor crece linealmente con el atributo y que cada capacidad añade un recargo porcentual:

```text
factor = 1 + atributo / ESCALA
tarifa = round(precio_base * dias * factor * (1 + recargo), 2)
```

Al dividir cada tarifa entre el precio base y los días se obtiene una expresión lineal `y = b + m * atributo`. La ordenada al origen `b` equivale a `1 + recargo` y la escala se obtiene con `ESCALA = b / m`.

| Subtipo  | Ejemplos normalizados (atributo, y) | Pendiente m | Intercepto b | ESCALA |
|----------|-------------------------------------|------------:|-------------:|-------:|
| Compacto | (800, 1.344), (1200, 1.456)         |     0.00028 |         1.12 |   4000 |
| Suv      | (5, 1.545), (7, 1.751)              |       0.103 |         1.03 |     10 |
| Van      | (500, 1.265), (1500, 1.495)         |     0.00023 |         1.15 |   5000 |

Por tanto, el seguro aporta 12 % y el GPS 3 %. La Van combina ambos por suma, obteniendo 15 %. La hipótesis alternativa de multiplicar los factores de recargo produciría 15.36 %, lo que no coincide con los ejemplos.

| Subtipo  | Comprobación                       | Tarifa (MXN) |
|----------|------------------------------------|-------------:|
| Compacto | 550 × 2 × (1 + 1200/4000) × 1.12   |      1601.60 |
| Compacto | 550 × 3 × (1 + 800/4000) × 1.12    |      2217.60 |
| Compacto | 550 × 1 × (1 + 1600/4000) × 1.12   |       862.40 |
| Suv      | 1100 × 2 × (1 + 7/10) × 1.03       |      3852.20 |
| Suv      | 1100 × 3 × (1 + 5/10) × 1.03       |      5098.50 |
| Suv      | 1100 × 1 × (1 + 8/10) × 1.03       |      2039.40 |
| Van      | 1400 × 2 × (1 + 1500/5000) × 1.15  |      4186.00 |
| Van      | 1400 × 3 × (1 + 500/5000) × 1.15   |      5313.00 |
| Van      | 1400 × 1 × (1 + 3500/5000) × 1.15  |      2737.00 |

Las pruebas 04 y 05 corresponden a las pruebas de aceptación de tarifas y capacidades. El 05/12/2026 se ejecutaron nuevamente las 14 pruebas de aceptación, obteniendo un resultado satisfactorio de 14 pruebas aprobadas en 0.39 segundos. Estos resultados respaldan las constantes deducidas y la resolución de la colisión de recargos mediante herencia múltiple.

### Descuentos por nivel

La hipótesis es que el descuento es proporcional al subtotal. Con el ejemplo de 2000 MXN, se calcula `descuento = 1 - total/subtotal`.

| Nivel    | Total de ejemplo | Descuento deducido |
|----------|-----------------:|-------------------:|
| BASICO   |             2000 |                0 % |
| PLATA    |             1900 |                5 % |
| ORO      |             1800 |               10 % |

Pruebas correspondientes: 06 (niveles) y 08 (totales).

### Tabla de transiciones

La clase `Contrato` representa el ciclo de vida de una renta mediante cuatro estados. El diccionario `TRANSICIONES` implementado en `modelo/transaccion.py` define los destinos permitidos:

| Estado actual | Estados permitidos  |
|---------------|---------------------|
| ABIERTA       | EN_CURSO, CANCELADA |
| EN_CURSO      | CERRADA, CANCELADA  |
| CERRADA       | Ninguno             |
| CANCELADA     | Ninguno             |

[Consultar el diagrama de estados del contrato](diagramas/Cambios/estados_RuedaLibre.png)

Un contrato nuevo inicia en estado `ABIERTA`. Solo puede recibir líneas mientras permanece abierto y requiere al menos una línea para pasar a `EN_CURSO`. `CERRADA` y `CANCELADA` son estados terminales.

El método `cambiar_estado()` protege la modificación mediante un candado y genera `ValueError` cuando la transición no está permitida o se intenta iniciar un contrato sin líneas. La interfaz presenta únicamente las opciones disponibles, pero la validación definitiva pertenece al dominio.

Durante las pruebas funcionales de la interfaz web previa se verificó la secuencia `ABIERTA → EN_CURSO → CERRADA`. También se intentó reabrir el contrato `CTR-0009` mediante una solicitud `PATCH` desde Swagger UI. El servidor devolvió HTTP 400 con el mensaje «Transición de estado no permitida», demostrando el rechazo de esa operación desde la API.

Este diseño aplica encapsulación, abstracción y concurrencia. La prueba automatizada 07 corresponde a las transiciones de estado.

### Diseño de la tabla `lineas`

Una línea contiene la referencia al vehículo y el número de días contratados. El contrato controla la creación y modificación de sus líneas, y únicamente permite agregarlas mientras se encuentra **ABIERTA**. La colección se expone de forma que el código externo no pueda modificar directamente su estructura interna.

La persistencia usa una tabla `lineas` diseñada para reflejar esta composición:

```sql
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
```

**Justificación de las decisiones:**

- `id` permite identificar individualmente cada renglón y conservar el orden de reconstrucción (`ORDER BY id`).
- `contrato` es una llave foránea obligatoria. `ON DELETE CASCADE` elimina sus líneas cuando se elimina el contrato propietario, evitando líneas huérfanas.
- `vehiculo` referencia un vehículo existente. `ON DELETE RESTRICT` impide borrar un vehículo que todavía está vinculado a líneas de renta y preserva la integridad del historial.
- `CHECK (dias >= 1)` rechaza duraciones inválidas. Con `PRAGMA foreign_keys = ON`, la base también rechaza referencias a contratos o vehículos inexistentes.

Prueba correspondiente: 13, incluida la restricción de referencias a contratos inexistentes. El DDL mostrado corresponde a `persistencia/conexion.py` del último ZIP revisado.

### Registro de contraejemplos

Consultar [BITACORA_IA.md](BITACORA_IA.md) para conocer las interacciones realizadas con asistentes de inteligencia artificial, los contraejemplos identificados, su análisis crítico, las correcciones aplicadas y las evidencias de verificación. No se atribuyen a un LLM las hipótesis alternativas anteriores sin evidencia de una interacción real.

## Capturas

### Interfaz de escritorio — PySide6

La interfaz de escritorio incluye las siguientes vistas:

| Vista       | Funcionalidad                                                                           |
|-------------|-----------------------------------------------------------------------------------------|
| Inicio      | Indicadores y contratos recientes.                                                      |
| Flotilla    | Alta, consulta, búsqueda, edición y eliminación de vehículos sin contratos asociados.   |
| Conductores | Alta, consulta, búsqueda, edición y eliminación de conductores sin contratos asociados. |
| Contratos   | Apertura, incorporación de líneas, importes y transiciones de estado.                   |
| Reportes    | Conteo por estado, ingresos por tipo, ticket promedio y vehículos más rentados.         |
| Eventos     | Registro descriptivo, revisiones periódicas y manuales, alertas y cancelaciones.        |
| Respaldos   | Generación de archivos de contratos mediante pickle.                                    |

Las siguientes capturas corresponden a la versión final de escritorio de RUEDA LIBRE, desarrollada con PySide6 y personalizada mediante QSS con una paleta azul pastel. Muestran las principales funcionalidades del sistema, los cuatro estados de los contratos (ABIERTA, EN_CURSO, CERRADA y CANCELADA) y el registro de las revisiones automáticas del monitor.

#### Panel general
Presenta un resumen de los vehículos, conductores, contratos e
indicadores principales de la arrendadora.

![Panel general](imagenes/inicio.png)

#### Catálogo de vehículos
Permite registrar, consultar y buscar vehículos, mostrando su clave,
tipo, tarifa base y características específicas.

![Catálogo de vehículos](imagenes/Flotilla.png)

#### Gestión de conductores
Permite registrar y consultar conductores, así como identificar
su nivel de descuento: BASICO, PLATA u ORO.

![Gestión de conductores](imagenes/conductores.png)

#### Gestión de contratos
Permite abrir contratos, agregar líneas de renta, consultar
importes y realizar las transiciones de estado permitidas.

![Gestión de contratos](imagenes/contratos.png)

#### Reportes
Presenta indicadores sobre los ingresos por tipo de vehículo,
la distribución de contratos por estado, los vehículos más
rentados y el ticket promedio.

![Reportes](imagenes/reportes.png)

#### Registro de actividad
Muestra las notificaciones generadas por el servicio mediante
el patrón Observer y la cola de eventos.

![Eventos](imagenes/eventos.png)

#### Respaldos
Permite generar respaldos de contratos mediante pickle y
realizar revisiones manuales del monitor de contratos.

![Respaldos](imagenes/respaldos.png)
**Guardar respaldo.** Permite seleccionar la ubicación y el nombre
del archivo `.pkl` donde se almacenará la información de los contratos.
![Respaldos](imagenes/guardar.png)
**Verificación del respaldo.** Permite comprobar que el archivo de
respaldo se haya generado correctamente en la ubicación seleccionada.
![Respaldos](imagenes/verficar.png)

## Requisitos de entrega

1. Todo el trabajo en un único repositorio Git, salvo el video, cuyo enlace se encuentra en este README.
2. Historial incremental con al menos un commit por cada grupo E02–E16 y las etiquetas `s1`, `s2` y `s3`.
3. README con instrucciones de ejecución, justificación de la tecnología de UI, decisiones de diseño y capturas.
4. Diagrama de clases actualizado en `diagramas/` y archivo `BITACORA_IA.md` completo.
5. Base de datos `datos.db` con al menos seis vehículos, tres conductores y cuatro contratos, uno por cada estado.
6. Video de demostración con duración máxima de cinco minutos y defensa oral con modificación en vivo, sin asistencia de IA.
7. El docente ejecutará su copia original de `pruebas_modelo.py` contra el código del proyecto.

**Referencia:** Booch, G., et al. (2007). *Object-Oriented Analysis and Design with Applications* (3.ª ed.). Addison-Wesley.
