# Bloque 2 · Configuración de AppSheet (guía manual exacta)

> **Estado: NO REALIZADA ni comprobada.** No he podido acceder a Google Sheets ni a AppSheet desde el entorno de trabajo (requieren la cuenta del centro). Esta guía indica qué introducir en cada pantalla. **Las expresiones no se han ejecutado en AppSheet**: al probarlas, anotad en `../bloque-4/incidencias.md` cualquier diferencia real. Las rutas de menú de AppSheet pueden variar ligeramente entre versiones.

Enlace a la app: **PENDIENTE** · Enlace a Google Sheets: **PENDIENTE**

## 1. Preparar Google Sheets

1. Con la cuenta del centro: Google Drive → Nuevo → Subir archivo → `datos/RayoLocal.xlsx` → abrir con Hojas de cálculo → *Archivo → Guardar como hoja de cálculo de Google*.
2. Comprobar que hay 6 pestañas (`Clientes`, `Zonas`, `Repartidores`, `Coberturas`, `Envios`, `Incidencias`), fila 1 solo con encabezados y fechas en formato `dd/mm/aaaa`.
3. Compartir con la pareja (editor) y con quien indique el profesor.
4. Las fechas de `FechaEnvio` de los envíos «de hoy» son `15/12/2026`. **Para las vistas «del día» hay que cambiar esas fechas a la fecha real de la prueba** (o crear envíos nuevos).

## 2. Crear la app

AppSheet → *Create → App → Start with existing data* → elegir la hoja. Nombre: **Rayo Local**. En *Data* añadir las 6 pestañas como tablas (*Add new table*). Marcar en cada tabla *Updates / Adds / Deletes* según corresponda (al menos *Adds* y *Updates*).

Identidad visual (*Settings → Theme*): color principal ámbar `#F5A623`, tema claro, icono de rayo. Display name de las tablas: Clientes, Zonas, Repartidores, Zonas que cubre, Envíos, Incidencias.

## 3. Columnas (Data → tabla → columnas)

**Key** = clave · **Label** = etiqueta · **Req** = Required · «Initial» = Initial value.

### Clientes
| Columna | Type | Key | Label | Req | Initial / otros |
|---|---|---|---|---|---|
| ClienteID | Text | ✔ | | | `UNIQUEID()` · Show? No |
| Nombre | Text | | ✔ | ✔ | |
| Telefono | Phone | | | ✔ | |
| Email | Email | | | | |
| Direccion | Address | | | ✔ | |

### Zonas
| Columna | Type | Key | Label | Req | Initial / otros |
|---|---|---|---|---|---|
| ZonaID | Text | ✔ | | | `UNIQUEID()` · Show? No |
| Nombre | Text | | ✔ | ✔ | |
| TarifaBase | Price | | | ✔ | Valid If: `[_THIS] > 0` · Error: «La tarifa debe ser mayor que 0» |
| Activa | Yes/No | | | | `TRUE` |

### Repartidores
| Columna | Type | Key | Label | Req | Initial / otros |
|---|---|---|---|---|---|
| RepartidorID | Text | ✔ | | | `UNIQUEID()` · Show? No |
| Nombre | Text | | ✔ | ✔ | |
| Telefono | Phone | | | ✔ | |
| Email | Email | | | ✔ | |
| Vehiculo | Enum | | | ✔ | Valores: `Moto`, `Furgoneta` · Base type Text · Input mode: Buttons |
| Matricula | Text | | | ✔ | |
| Activo | Yes/No | | | | `TRUE` |

### Coberturas (Display name: «Zonas que cubre»)
| Columna | Type | Key | Label | Req | Initial / otros |
|---|---|---|---|---|---|
| CoberturaID | Text | ✔ | | | `UNIQUEID()` · Show? No |
| RepartidorID | Ref | | | ✔ | Source table: Repartidores |
| ZonaID | Ref | | ✔ | ✔ | Source table: Zonas. *Label* mejor como virtual column `[RepartidorID].[Nombre] & " – " & [ZonaID].[Nombre]` (opcional) |

### Envios (Display name: «Envíos»)
Ordenar las columnas del formulario así: ClienteID, Destinatario, TelefonoDestinatario, DireccionOrigen, DireccionDestino, FechaEnvio, **Tamano, ZonaID, RepartidorID** (el repartidor al final, porque su validación usa tamaño y zona), Estado, Precio.

| Columna | Type | Key | Label | Req | Initial / otros |
|---|---|---|---|---|---|
| EnvioID | Text | ✔ | | | `UNIQUEID()` · Show? No |
| ClienteID | Ref | | | ✔ | Source: Clientes |
| ZonaID | Ref | | | ✔ | Source: Zonas · Valid If: `SELECT(Zonas[ZonaID], [Activa])` |
| RepartidorID | Ref | | | ✔ | Source: Repartidores · **Valid If: ver regla 1 (§4)** |
| Tamano | Enum | | | ✔ | Valores: `Pequeño`, `Mediano`, `Grande` · Buttons |
| DireccionOrigen | Address | | | ✔ | |
| DireccionDestino | Address | | | ✔ | |
| Destinatario | Text | | ✔ | ✔ | |
| TelefonoDestinatario | Phone | | | | |
| FechaEnvio | Date | | | ✔ | `TODAY()` |
| Estado | Enum | | | ✔ | Valores: `Recogido`, `En reparto`, `Entregado`, `Incidencia` · Initial `"Recogido"` · **Editable? `FALSE`** |
| Precio | Price | | | | **App formula: ver regla 2** · Editable? `FALSE` |

### Incidencias
| Columna | Type | Key | Label | Req | Initial / otros |
|---|---|---|---|---|---|
| IncidenciaID | Text | ✔ | | | `UNIQUEID()` · Show? No |
| EnvioID | Ref | | ✔ | ✔ | Source: Envios |
| Tipo | Enum | | | ✔ | `Destinatario ausente`, `Dirección incorrecta`, `Paquete dañado`, `Entrega rechazada`, `Otra` |
| Descripcion | LongText | | | | |
| Foto | Image | | | | (propuesta: opcional) |
| FechaHora | DateTime | | | ✔ | `NOW()` |
| Resuelta | Yes/No | | | | `FALSE` |

Tras configurar cada tabla: *Regenerate structure* si se cambian columnas de la hoja, y **comprobar que no hay avisos rojos**.

## 4. Reglas de negocio (detalle en `../bloque-3/reglas-negocio.md`)

**Regla 1 — Envios.RepartidorID → Valid If**
```
IF([Tamano] = "Grande",
   INTERSECT([ZonaID].[Related Coberturas].[RepartidorID],
             SELECT(Repartidores[RepartidorID], AND([Activo], [Vehiculo] = "Furgoneta"))),
   INTERSECT([ZonaID].[Related Coberturas].[RepartidorID],
             SELECT(Repartidores[RepartidorID], [Activo])))
```
Mensaje de error (*Invalid value error*): «Elige un repartidor activo que cubra la zona. Los paquetes grandes solo los lleva un repartidor con furgoneta.»
Nota: `Related Coberturas` es la columna virtual que AppSheet crea en Zonas por la referencia `Coberturas.ZonaID`; si tiene otro nombre en el editor, usar el que aparezca.

**Regla 2 — Envios.Precio → App formula**
```
[ZonaID].[TarifaBase] * SWITCH([Tamano], "Pequeño", 1, "Mediano", 1.5, "Grande", 2.5, 1)
```
Tarifas y multiplicadores **ficticios**, pendientes de validar con el cliente.

**Regla 3 — Estados.** `Estado` no editable a mano. En *Behavior → Actions*, tabla Envios, tres acciones:

| Acción | Tipo | Valor | Only if this condition is true | Mostrar |
|---|---|---|---|---|
| Iniciar reparto | Data: set the values of some columns in this row | `Estado = "En reparto"` | `[Estado] = "Recogido"` | Prominent |
| Marcar entregado | ídem | `Estado = "Entregado"` | `[Estado] = "En reparto"` | Prominent |
| Registrar incidencia | App: go to another view within this app | Target: `LINKTOFORM("Incidencias_Form", "EnvioID", [EnvioID])` | `[Estado] = "En reparto"` | Prominent |
| Pasar a incidencia (interna) | Data: set the values of some columns in this row | `Estado = "Incidencia"` | `TRUE` | Display mode: Hidden/Inline |

Para que el envío pase a «Incidencia» al guardar el formulario: en *Behavior → Actions*, tabla **Incidencias**, acción «Marcar envío con incidencia» → *Data: execute an action on a set of rows* → Referenced table: Envios · Referenced rows: `LIST([EnvioID])` · Referenced action: «Pasar a incidencia». Después, en la vista de formulario `Incidencias_Form` → *Behavior → Event actions → Form saved* → «Marcar envío con incidencia».

## 5. Vistas (UX → Views)

| Vista | Tabla / slice | Tipo | Función |
|---|---|---|---|
| **Envíos** (lista) | Envios | Table o Deck | Lista básica; botón + del formulario |
| **Detalle de envío** | Envios | Detail (automática) | Detalle básico; muestra acciones e incidencias relacionadas |
| **Nuevo envío** | Envios | Form (automática) | Formulario básico |
| **Mapa de entregas** | slice `Envios_Hoy` | Map | Columna de mapa: `DireccionDestino` |
| **Mis envíos de hoy** | slice `Mis_Envios_Hoy` | Deck | Lista del repartidor |
| Incidencias | Incidencias | Table | Consulta de incidencias (necesaria para ver lo registrado) |
| Incidencias_Form | Incidencias | Form | Alta de incidencia (con cámara para la foto) |

Slices (*Data → Slices*):
- `Envios_Hoy` — tabla Envios — Row filter: `[FechaEnvio] = TODAY()`
- `Mis_Envios_Hoy` — tabla Envios — Row filter: `AND([FechaEnvio] = TODAY(), [RepartidorID].[Email] = USEREMAIL())`

Para probar «Mis envíos de hoy» el correo de un repartidor debe ser la cuenta con la que se abre la app: **cambiad en vuestra copia de la hoja el email de un repartidor** (no subáis correos reales al repositorio).

Menú principal sugerido: Mis envíos de hoy · Mapa de entregas · Envíos · Incidencias · (resto de tablas en el menú).

No se crea panel de incidencias ni dashboards (fuera de alcance salvo que lo acuerde el profesor).

## 6. Acceso

*Share*: añadir la cuenta del profesor y de la pareja revisora. Anotar aquí el acceso de prueba: **PENDIENTE**.

## 7. Comprobaciones del bloque 2 (anotar resultado real)

| Comprobación | Resultado |
|---|---|
| Lista de envíos visible | Pendiente |
| Abrir ENV-002 muestra su detalle (cliente, zona, repartidor) | Pendiente |
| Añadir un envío con el formulario | Pendiente |
| Las referencias se eligen con desplegable y muestran nombres, no IDs | Pendiente |
| Guardar sin destino → error de campo obligatorio | Pendiente |
| Tras sincronizar, la fila nueva aparece en Sheets con ID nuevo | Pendiente |
