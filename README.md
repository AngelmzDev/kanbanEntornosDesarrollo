# Mensajería Rayo Local — Proyecto trimestral (Entornos de Desarrollo, 1.º DAM)

Cliente 04 de `Proyecto_AppSheet_1DAM.pdf`: empresa de reparto con 8 repartidores (moto y furgoneta). La app (Google AppSheet sobre Google Sheets) sustituye a WhatsApp para asignar envíos, seguir su estado, registrar incidencias con foto y ver las entregas del día en un mapa.

> **Estado:** documentación, diagramas y datos de ejemplo preparados. Pendiente: la app de AppSheet (requiere la cuenta del centro), el tablero Kanban y la ejecución de pruebas. El detalle está en la tabla de seguimiento.

## Enlaces

| Recurso | Enlace |
|---|---|
| Repositorio GitHub | https://github.com/AngelmzDev/kanbanEntornosDesarrollo |
| Tablero Kanban | **PENDIENTE** (ver `documentacion/bloque-1/kanban.md`) |
| Google Sheets | **PENDIENTE** (subir `datos/RayoLocal.xlsx`) |
| App AppSheet | **PENDIENTE** (seguir `documentacion/bloque-2/configuracion-appsheet.md`) |

## Estructura

```
documentacion/bloque-1  requisitos, historias, criterios, kanban
documentacion/bloque-2  modelo de datos, configuración de AppSheet
documentacion/bloque-3  reglas de negocio
documentacion/bloque-4  pruebas de caja negra, análisis de regla, incidencias
diagramas/              5 diagramas UML (.drawio) + versión Mermaid (README)
datos/RayoLocal.xlsx    datos ficticios, una pestaña por tabla
scripts/                auxiliares: generar datos/diagramas y crear issues
CHANGELOG.md
```

## Seguimiento de requisitos del profesor

Estados: **Completado** (hecho y verificado), **Parcial** (hecho, falta revisión o ejecución), **Pendiente**, **Bloqueado** (necesita un acceso externo).

| Requisito del profesor | Bloque | Evidencia | Estado real |
|---|---|---|---|
| Documento breve de requisitos | 1 | `documentacion/bloque-1/requisitos.md` | Parcial (pendiente de acordar el alcance) |
| 6–8 historias de usuario | 1 | `historias-usuario.md` (8) | Parcial |
| Criterios de aceptación | 1 | `criterios-aceptacion.md` | Parcial |
| Diagrama de casos de uso | 1 | `diagramas/casos-de-uso.drawio` | Parcial (XML válido; no visto en Draw.io) |
| Tablero Kanban (Pendiente/En proceso/Terminado) con reglas | 1 | `kanban.md`, `scripts/tareas-kanban.csv` | **Bloqueado** (sin acceso a GitHub); reglas y tareas redactadas |
| Enlace o captura del tablero | 1 | — | **Bloqueado** |
| 4–6 tablas relacionadas | 2 | `modelo-datos.md` (6) | Completado (diseño) |
| Relación 1:N y tabla que conecta dos entidades | 2 | Cliente→Envío…; `Coberturas` | Completado (diseño) |
| Clave por tabla y tipos adecuados | 2 | `modelo-datos.md` | Completado (diseño) |
| Diagrama de clases | 2 | `diagramas/clases.drawio` | Parcial (XML válido; no visto en Draw.io) |
| Hoja de cálculo con datos ficticios (5–10 filas/tabla orientativo) | 2 | `datos/RayoLocal.xlsx` (integridad comprobada con script) | Parcial (falta subirla a Google Sheets) |
| Primera versión navegable en AppSheet (lista, detalle, formulario) | 2 | `configuracion-appsheet.md` (guía) | **Bloqueado** |
| Enlace a la primera versión | 2 | — | **Bloqueado** |
| Regla 1: validación (grande ⇒ furgoneta; zona) | 3 | `reglas-negocio.md` | Parcial (diseñada, no implementada) |
| Regla 2: cálculo de precio | 3 | `reglas-negocio.md` (tarifas ficticias) | Parcial (diseñada, no implementada) |
| Regla 3: cambio de estado | 3 | `reglas-negocio.md` | Parcial (diseñada, no implementada) |
| ≥ 2 vistas/funciones adicionales (mapa, «Mis envíos de hoy») | 3 | `configuracion-appsheet.md` §5 | **Bloqueado** (no implementadas) |
| Diagrama de actividad | 3 | `diagramas/actividad.drawio` | Parcial (hay que contrastarlo con la app real) |
| Diagrama de estados | 3 | `diagramas/estados.drawio` | Parcial |
| Diagrama de secuencia | 3 | `diagramas/secuencia.drawio` | Parcial |
| Registro breve de cambios | 3 | `CHANGELOG.md` | Parcial (solo cambios de documentación) |
| ≥ 5 casos de caja negra (plantilla para otra pareja) | 4 | `pruebas-caja-negra.md` (15) | Parcial (plantilla lista; **0 ejecutados**) |
| Análisis de una regla | 4 | `analisis-regla.md` | Parcial (análisis hecho sobre la expresión propuesta; sin captura ni ejecución) |
| Registro de incidencias y correcciones | 4 | `incidencias.md` | Parcial (plantilla vacía, sin errores reales) |
| Enlaces y permisos funcionando | 4 | — | **Pendiente** |
| Demostración final por los dos integrantes | 4 | — | **Pendiente** (la hace la pareja) |

## Decisiones y supuestos

- Se ha añadido la tabla **Coberturas** (Repartidor ↔ Zona) para tener una tabla de conexión real; con las cinco tablas sugeridas no se cumple ese requisito.
- No se incluye «panel de incidencias» ni acceso de los comercios a la app.
- Tarifas y multiplicadores de precio **ficticios**.
- No se ha localizado `Entornos_1DAM_Analisis_y_Planificacion.pdf`; el bloque 1 se basa en el enunciado general.
- No se han inventado responsables, fechas ni avances: las tareas del Kanban están sin asignar.

## Comprobaciones disponibles

```
py scripts/generar_datos.py       # regenera el xlsx y comprueba claves, referencias y reglas
py scripts/generar_diagramas.py   # regenera los .drawio
```
