# Bloque 2 · Modelo de datos

Seis tablas (el enunciado exige entre 4 y 6). Diagrama UML: `diagramas/clases.drawio` (y su versión Mermaid en `diagramas/README.md`). Datos: `datos/RayoLocal.xlsx`.

## Decisión sobre la tabla de conexión

El enunciado exige **una relación 1:N** y **una tabla que conecte otras dos entidades** (ejemplo: Matrículas entre Alumnos y Grupos). Las cinco tablas sugeridas en la ficha (Clientes, Envíos, Repartidores, Zonas, Incidencias) cumplen el 1:N, pero **no tienen una tabla intermedia propiamente dicha**: Envíos referencia a otras tablas, pero no resuelve una relación N:M.

La ficha dice «asignar cada envío a un repartidor **según la zona**»: un repartidor puede atender varias zonas y una zona tiene varios repartidores. Es una relación N:M real, que se resuelve con una sexta tabla, **Coberturas** (Repartidor ↔ Zona). Así se cumple el requisito y la regla de asignación por zona se puede validar con datos. Total: 6 tablas, dentro del límite.

## Relaciones

| Relación | Tipo | Multiplicidad | Referencia guardada en |
|---|---|---|---|
| Cliente — Envío | 1:N | 1 — 0..* | `Envios.ClienteID` |
| Zona — Envío (destino) | 1:N | 1 — 0..* | `Envios.ZonaID` |
| Repartidor — Envío | 1:N | 1 — 0..* | `Envios.RepartidorID` |
| Envío — Incidencia | 1:N | 1 — 0..* | `Incidencias.EnvioID` |
| Repartidor — Zona | N:M | resuelta con **Coberturas** | `Coberturas.RepartidorID`, `Coberturas.ZonaID` |

## Tablas y campos

Tipos AppSheet. **Oblig.** = obligatorio (Required). PK = clave primaria (Key). Los ID se guardan como texto.

### Clientes (comercios que envían)

| Campo | Tipo | Clave/Ref | Oblig. | Valores | Finalidad |
|---|---|---|---|---|---|
| ClienteID | Text | PK | Sí | `CLI-01`… / `UNIQUEID()` | Identifica al comercio |
| Nombre | Text | Label | Sí | | Nombre del comercio |
| Telefono | Phone | | Sí | | Contacto |
| Email | Email | | No | | Contacto |
| Direccion | Address | | Sí | | Dirección de recogida (origen por defecto) |

### Zonas

| Campo | Tipo | Clave/Ref | Oblig. | Valores | Finalidad |
|---|---|---|---|---|---|
| ZonaID | Text | PK | Sí | `ZON-01`… | Identifica la zona |
| Nombre | Text | Label | Sí | | Centro, Norte, Sur… |
| TarifaBase | Price | | Sí | > 0 | Precio de un paquete pequeño (**ficticio**) |
| Activa | Yes/No | | Sí | | Zona en servicio |

### Repartidores

| Campo | Tipo | Clave/Ref | Oblig. | Valores | Finalidad |
|---|---|---|---|---|---|
| RepartidorID | Text | PK | Sí | `REP-01`… | Identifica al repartidor |
| Nombre | Text | Label | Sí | | Nombre (ficticio) |
| Telefono | Phone | | Sí | | Contacto |
| Email | Email | | Sí | | Cuenta con la que entra a la app (para «Mis envíos de hoy») |
| Vehiculo | Enum | | Sí | Moto, Furgoneta | Determina si puede llevar paquetes grandes |
| Matricula | Text | | Sí | | Matrícula (ficticia) |
| Activo | Yes/No | | Sí | | Disponible para recibir envíos |

### Coberturas (tabla de conexión Repartidor ↔ Zona)

| Campo | Tipo | Clave/Ref | Oblig. | Valores | Finalidad |
|---|---|---|---|---|---|
| CoberturaID | Text | PK | Sí | `COB-01`… | Identifica la fila |
| RepartidorID | Ref → Repartidores | Ref | Sí | | Repartidor |
| ZonaID | Ref → Zonas | Ref | Sí | | Zona que cubre |

Restricción adicional: la pareja `RepartidorID + ZonaID` no debe repetirse (se comprueba en los datos; en la app se controla con una Valid If opcional).

### Envios

| Campo | Tipo | Clave/Ref | Oblig. | Valores | Finalidad |
|---|---|---|---|---|---|
| EnvioID | Text | PK | Sí | `ENV-001`… / `UNIQUEID()` | Identifica el envío |
| ClienteID | Ref → Clientes | Ref | Sí | | Comercio remitente |
| ZonaID | Ref → Zonas | Ref | Sí | | Zona de destino |
| RepartidorID | Ref → Repartidores | Ref | Sí | solo válidos (regla 1) | Repartidor asignado |
| Tamano | Enum | | Sí | Pequeño, Mediano, Grande | Condiciona vehículo y precio |
| DireccionOrigen | Address | | Sí | | Origen (por defecto, la del cliente) |
| DireccionDestino | Address | | Sí | | Destino (se usa en el mapa) |
| Destinatario | Text | | Sí | | Quién recibe |
| TelefonoDestinatario | Phone | | No | | Contacto del destinatario |
| FechaEnvio | Date | | Sí | por defecto hoy | Día del reparto |
| Estado | Enum | | Sí | Recogido, En reparto, Entregado, Incidencia | Ciclo de vida (regla 3); inicia en Recogido |
| Precio | Price | | Calculado | ≥ 0 | Precio por zona y tamaño (regla 2) |

### Incidencias

| Campo | Tipo | Clave/Ref | Oblig. | Valores | Finalidad |
|---|---|---|---|---|---|
| IncidenciaID | Text | PK | Sí | `INC-001`… | Identifica la incidencia |
| EnvioID | Ref → Envios | Ref | Sí | | Envío afectado |
| Tipo | Enum | | Sí | Destinatario ausente, Dirección incorrecta, Paquete dañado, Entrega rechazada, Otra | Motivo |
| Descripcion | LongText | | No | | Detalle |
| Foto | Image | | No (propuesta) | | Fotografía de la incidencia |
| FechaHora | DateTime | | Sí | por defecto ahora | Cuándo ocurrió |
| Resuelta | Yes/No | | Sí | por defecto No | Seguimiento |

## Decisiones de diseño

- **Tarifas**: no se crea tabla de tarifas. El precio se calcula con `Zonas.TarifaBase` y un multiplicador por tamaño dentro de la fórmula, para no superar 6 tablas ni añadir complejidad.
- **Precio guardado**: se almacena en el envío para conservar el precio aplicado aunque cambie la tarifa después.
- **Zona**: es la zona **de destino**. El origen es una dirección de texto.
- **Estado** vive en Envios; las incidencias no tienen estado propio de flujo (solo `Resuelta`).

## Comprobación de integridad

`py scripts/generar_datos.py` regenera el libro y comprueba: claves únicas, referencias válidas, repartidor que cubre la zona, paquetes grandes solo con furgoneta, precio coherente y coincidencia entre estado «Incidencia» y la tabla Incidencias. Resultado de la última ejecución: **OK** (8 clientes, 6 zonas, 8 repartidores, 14 coberturas, 12 envíos, 5 incidencias).
