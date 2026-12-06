# TODO — Renta de vehículos

Total: **146** tareas en 16 grupos.

| Grupo | Tema                                         | Tareas  | Semana |
|-------|----------------------------------------------|---------|--------|
| E01   | Configuración del proyecto                   | 3       | 1      |
| E02   | Contrato raíz (abstracción)                  | 4       | 1      |
| E03   | Clave (identidad)                            | 3       | 1      |
| E04   | Clase base abstracta                         | 7       | 1      |
| E05   | Subtipos y capacidades (herencia múltiple)   | 30      | 2      |
| E06   | Actor y niveles (Singleton)                  | 15      | 2      |
| E07   | Transacción, estados y composición           | 16      | 2      |
| E08   | Totales                                      | 4       | 2      |
| E09   | Catálogo (agregación)                        | 8       | 3      |
| E10   | Tipos anidados y locales                     | 1       | 3      |
| E11   | Programación funcional                       | 8       | 3      |
| E12   | Concurrencia y monitor                       | 8       | 3      |
| E13   | Persistencia SQLite                          | 15      | 4      |
| E14   | Respaldo pickle                              | 5       | 4      |
| E15   | Servicio y eventos                           | 15      | 4      |
| E16   | Reportes                                     | 4       | 4      |

## Detalle

| Grupo | Archivo                                        | Línea | Tarea                                                                   |
|-------|------------------------------------------------|-------|-------------------------------------------------------------------------|
| E01   | `pyproject.toml`                               | 6     | escribe tu nombre y correo institucional                                |
| E01   | `pyproject.toml`                               | 11    | conserva sólo la tecnología de UI que elijas (tkinter viene con Python) |
| E01   | `renta_vehiculos/__init__.py`                  | 13    | implementar `info`                                                      |
| E02   | `renta_vehiculos/modelo/contrato.py`           | 25    | implementar `Tarifable.cotizar`                                         |
| E02   | `renta_vehiculos/modelo/contrato.py`           | 30    | implementar `Tarifable.cotizar_con_iva`                                 |
| E02   | `renta_vehiculos/modelo/contrato.py`           | 40    | implementar `Tarifable.redondear`                                       |
| E02   | `renta_vehiculos/modelo/contrato.py`           | 46    | implementar `Tarifable.moneda`                                          |
| E03   | `renta_vehiculos/modelo/clave.py`              | 20    | implementar `Clave.es_valida`                                           |
| E03   | `renta_vehiculos/modelo/clave.py`              | 30    | implementar `Clave.siguiente`                                           |
| E03   | `renta_vehiculos/modelo/clave.py`              | 36    | implementar `Clave.registrar`                                           |
| E04   | `renta_vehiculos/modelo/elemento.py`           | 23    | implementar `Vehiculo.__init__`                                         |
| E04   | `renta_vehiculos/modelo/elemento.py`           | 29    | implementar `Vehiculo.clave`                                            |
| E04   | `renta_vehiculos/modelo/elemento.py`           | 35    | implementar `Vehiculo.nombre`                                           |
| E04   | `renta_vehiculos/modelo/elemento.py`           | 40    | implementar `Vehiculo.nombre`                                           |
| E04   | `renta_vehiculos/modelo/elemento.py`           | 46    | implementar `Vehiculo.precio_base`                                      |
| E04   | `renta_vehiculos/modelo/elemento.py`           | 51    | implementar `Vehiculo.precio_base`                                      |
| E04   | `renta_vehiculos/modelo/elemento.py`           | 73    | implementar `Vehiculo._calcular`                                        |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 78    | implementar `Vehiculo.copiar`                                           |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 90    | implementar `Vehiculo.crear`                                            |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 112   | valor por deducir de los ejemplos (§6)                                  |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 115   | implementar `ConSeguro.recargo`                                         |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 119   | implementar `ConSeguro.etiquetas`                                       |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 126   | valor por deducir de los ejemplos (§6)                                  |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 129   | implementar `ConGps.recargo`                                            |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 133   | implementar `ConGps.etiquetas`                                          |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 140   | declarar las capacidades que hereda y su orden (§6 y prueba 05)         |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 145   | valor por deducir de los ejemplos (§6)                                  |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 148   | implementar `Compacto.__init__`                                         |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 154   | implementar `Compacto.cilindrada_cc`                                    |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 159   | implementar `Compacto.cilindrada_cc`                                    |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 164   | implementar `Compacto.factor`                                           |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 168   | implementar `Compacto.valor_atributo`                                   |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 175   | declarar las capacidades que hereda y su orden (§6 y prueba 05)         |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 180   | valor por deducir de los ejemplos (§6)                                  |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 183   | implementar `Suv.__init__`                                              |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 189   | implementar `Suv.plazas`                                                |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 194   | implementar `Suv.plazas`                                                |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 199   | implementar `Suv.factor`                                                |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 203   | implementar `Suv.valor_atributo`                                        |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 210   | declarar las capacidades que hereda y su orden (§6 y prueba 05)         |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 215   | valor por deducir de los ejemplos (§6)                                  |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 218   | implementar `Van.__init__`                                              |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 224   | implementar `Van.carga_kg`                                              |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 229   | implementar `Van.carga_kg`                                              |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 234   | implementar `Van.factor`                                                |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 238   | implementar `Van.valor_atributo`                                        |
| E05   | `renta_vehiculos/modelo/elemento.py`           | 243   | implementar `Van.recargo`                                               |
| E06   | `renta_vehiculos/modelo/actor.py`              | 22    | implementar `Nivel.__new__`                                             |
| E06   | `renta_vehiculos/modelo/actor.py`              | 32    | implementar `Nivel.desde_nombre`                                        |
| E06   | `renta_vehiculos/modelo/actor.py`              | 46    | implementar `Basico.descuento`                                          |
| E06   | `renta_vehiculos/modelo/actor.py`              | 57    | implementar `Plata.descuento`                                           |
| E06   | `renta_vehiculos/modelo/actor.py`              | 68    | implementar `Oro.descuento`                                             |
| E06   | `renta_vehiculos/modelo/actor.py`              | 81    | implementar `Conductor.__init__`                                        |
| E06   | `renta_vehiculos/modelo/actor.py`              | 87    | implementar `Conductor.desde_texto`                                     |
| E06   | `renta_vehiculos/modelo/actor.py`              | 92    | implementar `Conductor.clave`                                           |
| E06   | `renta_vehiculos/modelo/actor.py`              | 97    | implementar `Conductor.nombre`                                          |
| E06   | `renta_vehiculos/modelo/actor.py`              | 102   | implementar `Conductor.nombre`                                          |
| E06   | `renta_vehiculos/modelo/actor.py`              | 107   | implementar `Conductor.correo`                                          |
| E06   | `renta_vehiculos/modelo/actor.py`              | 112   | implementar `Conductor.correo`                                          |
| E06   | `renta_vehiculos/modelo/actor.py`              | 117   | implementar `Conductor.nivel`                                           |
| E06   | `renta_vehiculos/modelo/actor.py`              | 122   | implementar `Conductor.nivel`                                           |
| E06   | `renta_vehiculos/modelo/actor.py`              | 127   | implementar `Conductor.descuento`                                       |
| E07   | `renta_vehiculos/modelo/transaccion.py`        | 26    | traducir el diagrama de estados (§6) a una tabla de transiciones        |
| E07   | `renta_vehiculos/modelo/transaccion.py`        | 33    | implementar `Contrato.Linea.__init__`                                   |
| E07   | `renta_vehiculos/modelo/transaccion.py`        | 39    | implementar `Contrato.Linea.contenedora`                                |
| E07   | `renta_vehiculos/modelo/transaccion.py`        | 44    | implementar `Contrato.Linea.vehiculo`                                   |
| E07   | `renta_vehiculos/modelo/transaccion.py`        | 49    | implementar `Contrato.Linea.dias`                                       |
| E07   | `renta_vehiculos/modelo/transaccion.py`        | 65    | implementar `Contrato.__init__`                                         |
| E07   | `renta_vehiculos/modelo/transaccion.py`        | 70    | implementar `Contrato.clave`                                            |
| E07   | `renta_vehiculos/modelo/transaccion.py`        | 75    | implementar `Contrato.conductor`                                        |
| E07   | `renta_vehiculos/modelo/transaccion.py`        | 80    | implementar `Contrato.fecha`                                            |
| E07   | `renta_vehiculos/modelo/transaccion.py`        | 85    | implementar `Contrato.estado`                                           |
| E07   | `renta_vehiculos/modelo/transaccion.py`        | 91    | implementar `Contrato.lineas`                                           |
| E07   | `renta_vehiculos/modelo/transaccion.py`        | 96    | implementar `Contrato.agregar`                                          |
| E07   | `renta_vehiculos/modelo/transaccion.py`        | 101   | implementar `Contrato._restaurar_linea`                                 |
| E07   | `renta_vehiculos/modelo/transaccion.py`        | 110   | implementar `Contrato.cambiar_estado`                                   |
| E07   | `renta_vehiculos/modelo/transaccion.py`        | 115   | implementar `Contrato.antiguedad`                                       |
| E07   | `renta_vehiculos/modelo/transaccion.py`        | 144   | implementar `Contrato.__str__`                                          |
| E08   | `renta_vehiculos/modelo/transaccion.py`        | 54    | implementar `Contrato.Linea.importe`                                    |
| E08   | `renta_vehiculos/modelo/transaccion.py`        | 120   | implementar `Contrato.subtotal`                                         |
| E08   | `renta_vehiculos/modelo/transaccion.py`        | 125   | implementar `Contrato.descuento`                                        |
| E08   | `renta_vehiculos/modelo/transaccion.py`        | 130   | implementar `Contrato.total`                                            |
| E09   | `renta_vehiculos/modelo/catalogo.py`           | 15    | implementar `Flotilla.__init__`                                         |
| E09   | `renta_vehiculos/modelo/catalogo.py`           | 20    | implementar `Flotilla.agregar`                                          |
| E09   | `renta_vehiculos/modelo/catalogo.py`           | 25    | implementar `Flotilla.obtener`                                          |
| E09   | `renta_vehiculos/modelo/catalogo.py`           | 29    | implementar `Flotilla.quitar`                                           |
| E09   | `renta_vehiculos/modelo/catalogo.py`           | 34    | implementar `Flotilla.todos`                                            |
| E09   | `renta_vehiculos/modelo/catalogo.py`           | 38    | implementar `Flotilla.__len__`                                          |
| E09   | `renta_vehiculos/modelo/catalogo.py`           | 47    | implementar `Flotilla.buscar`                                           |
| E09   | `renta_vehiculos/modelo/catalogo.py`           | 52    | implementar `Flotilla.ordenados`                                        |
| E10   | `renta_vehiculos/modelo/catalogo.py`           | 67    | implementar `Flotilla.resumen_por_tipo`                                 |
| E11   | `renta_vehiculos/funcional/reglas.py`          | 23    | implementar `Regla.__call__`                                            |
| E11   | `renta_vehiculos/funcional/reglas.py`          | 28    | implementar `Regla.y`                                                   |
| E11   | `renta_vehiculos/funcional/reglas.py`          | 33    | implementar `Regla.o`                                                   |
| E11   | `renta_vehiculos/funcional/reglas.py`          | 38    | implementar `Regla.negar`                                               |
| E11   | `renta_vehiculos/funcional/reglas.py`          | 47    | implementar `precio_maximo`                                             |
| E11   | `renta_vehiculos/funcional/reglas.py`          | 53    | implementar `de_tipo`                                                   |
| E11   | `renta_vehiculos/funcional/reglas.py`          | 59    | implementar `filtrar`                                                   |
| E11   | `renta_vehiculos/funcional/reglas.py`          | 65    | implementar `aplicar`                                                   |
| E12   | `renta_vehiculos/concurrencia/tarea.py`        | 15    | implementar `TareaPeriodica.__init__`                                   |
| E12   | `renta_vehiculos/concurrencia/tarea.py`        | 20    | implementar `TareaPeriodica.run`                                        |
| E12   | `renta_vehiculos/concurrencia/tarea.py`        | 25    | implementar `TareaPeriodica.detener`                                    |
| E12   | `renta_vehiculos/servicio/servicio.py`         | 39    | implementar `ServicioFlotilla.Monitor.__init__`                         |
| E12   | `renta_vehiculos/servicio/servicio.py`         | 43    | implementar `ServicioFlotilla.Monitor.ejecutar`                         |
| E12   | `renta_vehiculos/servicio/servicio.py`         | 125   | implementar `ServicioFlotilla.revisar`                                  |
| E12   | `renta_vehiculos/servicio/servicio.py`         | 129   | implementar `ServicioFlotilla.iniciar_monitor`                          |
| E12   | `renta_vehiculos/servicio/servicio.py`         | 133   | implementar `ServicioFlotilla.detener_monitor`                          |
| E13   | `renta_vehiculos/persistencia/conexion.py`     | 42    | implementar `abrir`                                                     |
| E13   | `renta_vehiculos/persistencia/conexion.py`     | 49    | implementar `transaccion`                                               |
| E13   | `renta_vehiculos/persistencia/repositorios.py` | 55    | implementar `RepositorioVehiculo.guardar`                               |
| E13   | `renta_vehiculos/persistencia/repositorios.py` | 60    | implementar `RepositorioVehiculo.guardar_varios`                        |
| E13   | `renta_vehiculos/persistencia/repositorios.py` | 64    | implementar `RepositorioVehiculo.obtener`                               |
| E13   | `renta_vehiculos/persistencia/repositorios.py` | 68    | implementar `RepositorioVehiculo.todos`                                 |
| E13   | `renta_vehiculos/persistencia/repositorios.py` | 73    | implementar `RepositorioVehiculo._mapear`                               |
| E13   | `renta_vehiculos/persistencia/repositorios.py` | 81    | implementar `RepositorioConductor.guardar`                              |
| E13   | `renta_vehiculos/persistencia/repositorios.py` | 85    | implementar `RepositorioConductor.obtener`                              |
| E13   | `renta_vehiculos/persistencia/repositorios.py` | 89    | implementar `RepositorioConductor.todos`                                |
| E13   | `renta_vehiculos/persistencia/repositorios.py` | 93    | implementar `RepositorioConductor._mapear`                              |
| E13   | `renta_vehiculos/persistencia/repositorios.py` | 112   | implementar `RepositorioContrato.guardar`                               |
| E13   | `renta_vehiculos/persistencia/repositorios.py` | 116   | implementar `RepositorioContrato.obtener`                               |
| E13   | `renta_vehiculos/persistencia/repositorios.py` | 120   | implementar `RepositorioContrato.todos`                                 |
| E13   | `renta_vehiculos/persistencia/repositorios.py` | 125   | implementar `RepositorioContrato._mapear`                               |
| E14   | `renta_vehiculos/modelo/transaccion.py`        | 135   | implementar `Contrato.__getstate__`                                     |
| E14   | `renta_vehiculos/modelo/transaccion.py`        | 140   | implementar `Contrato.__setstate__`                                     |
| E14   | `renta_vehiculos/persistencia/respaldo.py`     | 16    | implementar `respaldar`                                                 |
| E14   | `renta_vehiculos/persistencia/respaldo.py`     | 26    | implementar `restaurar`                                                 |
| E14   | `renta_vehiculos/servicio/servicio.py`         | 142   | implementar `ServicioFlotilla.respaldar`                                |
| E15   | `renta_vehiculos/eventos/oyentes.py`           | 26    | implementar `OyenteMemoria.notificar`                                   |
| E15   | `renta_vehiculos/eventos/oyentes.py`           | 37    | implementar `OyenteCola.notificar`                                      |
| E15   | `renta_vehiculos/eventos/oyentes.py`           | 42    | implementar `OyenteCola.pendientes`                                     |
| E15   | `renta_vehiculos/servicio/servicio.py`         | 61    | implementar `ServicioFlotilla.__enter__`                                |
| E15   | `renta_vehiculos/servicio/servicio.py`         | 70    | implementar `ServicioFlotilla.__exit__`                                 |
| E15   | `renta_vehiculos/servicio/servicio.py`         | 75    | implementar `ServicioFlotilla.suscribir`                                |
| E15   | `renta_vehiculos/servicio/servicio.py`         | 79    | implementar `ServicioFlotilla._emitir`                                  |
| E15   | `renta_vehiculos/servicio/servicio.py`         | 84    | implementar `ServicioFlotilla.registrar_vehiculo`                       |
| E15   | `renta_vehiculos/servicio/servicio.py`         | 88    | implementar `ServicioFlotilla.registrar_conductor`                      |
| E15   | `renta_vehiculos/servicio/servicio.py`         | 92    | implementar `ServicioFlotilla.conductores`                              |
| E15   | `renta_vehiculos/servicio/servicio.py`         | 97    | implementar `ServicioFlotilla.abrir`                                    |
| E15   | `renta_vehiculos/servicio/servicio.py`         | 101   | implementar `ServicioFlotilla.agregar_linea`                            |
| E15   | `renta_vehiculos/servicio/servicio.py`         | 105   | implementar `ServicioFlotilla.cambiar_estado`                           |
| E15   | `renta_vehiculos/servicio/servicio.py`         | 110   | implementar `ServicioFlotilla.contratos`                                |
| E15   | `renta_vehiculos/servicio/servicio.py`         | 114   | implementar `ServicioFlotilla._requerir`                                |
| E16   | `renta_vehiculos/servicio/servicio.py`         | 148   | implementar `ServicioFlotilla.conteo_por_estado`                        |
| E16   | `renta_vehiculos/servicio/servicio.py`         | 153   | implementar `ServicioFlotilla.ingresos_por_tipo`                        |
| E16   | `renta_vehiculos/servicio/servicio.py`         | 158   | implementar `ServicioFlotilla.top_vehiculos`                            |
| E16   | `renta_vehiculos/servicio/servicio.py`         | 163   | implementar `ServicioFlotilla.ticket_promedio`                          |
