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

| Requisito del profesor | Bloque | Evidencia | Estado |
|---|---|---|---|
| Documento breve de requisitos | 1 | `documentacion/bloque-1/requisitos.md` | Parcial |
| 6–8 historias de usuario | 1 | `historias-usuario.md` (8) | Parcial |
| Criterios de aceptación | 1 | `criterios-aceptacion.md` | Parcial |
| Diagrama de casos de uso | 1 | `diagramas/casos-de-uso.drawio` | Parcial |
| Tablero Kanban (Pendiente/En proceso/Terminado) con reglas | 1 | `kanban.md`, `scripts/tareas-kanban.csv` | **Bloqueado**; reglas y tareas redactadas |
| Enlace o captura del tablero | 1 | — | **Bloqueado** |
| 4–6 tablas relacionadas | 2 | `modelo-datos.md` (6) | Completado |
| Relación 1:N y tabla que conecta dos entidades | 2 | Cliente→Envío…; `Coberturas` | Completado |
| Clave por tabla y tipos adecuados | 2 | `modelo-datos.md` | Completado |
| Diagrama de clases | 2 | `diagramas/clases.drawio` | Parcial |
| Hoja de cálculo con datos ficticios (5–10 filas/tabla orientativo) | 2 | `datos/RayoLocal.xlsx` (integridad comprobada con script) | Parcial |
| Primera versión navegable en AppSheet (lista, detalle, formulario) | 2 | `configuracion-appsheet.md` (guía) | **Bloqueado** |
| Enlace a la primera versión | 2 | — | **Bloqueado** |
| Regla 1: validación (grande ⇒ furgoneta; zona) | 3 | `reglas-negocio.md` | Parcial |
| Regla 2: cálculo de precio | 3 | `reglas-negocio.md` (tarifas ficticias) | Parcial |
| Regla 3: cambio de estado | 3 | `reglas-negocio.md` | Parcial |
| ≥ 2 vistas/funciones adicionales (mapa, «Mis envíos de hoy») | 3 | `configuracion-appsheet.md` §5 | **Bloqueado** |
| Diagrama de actividad | 3 | `diagramas/actividad.drawio` | Parcial |
| Diagrama de estados | 3 | `diagramas/estados.drawio` | Parcial |
| Diagrama de secuencia | 3 | `diagramas/secuencia.drawio` | Parcial |
| Registro breve de cambios | 3 | `CHANGELOG.md` | Parcial |
| ≥ 5 casos de caja negra (plantilla para otra pareja) | 4 | `pruebas-caja-negra.md` (15) | Parcial |
| Análisis de una regla | 4 | `analisis-regla.md` | Parcial |
| Registro de incidencias y correcciones | 4 | `incidencias.md` | Parcial |
| Enlaces y permisos funcionando | 4 | — | **Pendiente** |
| Demostración final por los dos integrantes | 4 | — | **Pendiente** |

## Decisiones y supuestos

- Se ha añadido la tabla **Coberturas** (Repartidor ↔ Zona) para tener una tabla de conexión real; con las cinco tablas sugeridas no se cumple ese requisito.
- No se incluye «panel de incidencias» ni acceso de los comercios a la app.
- Tarifas y multiplicadores de precio **ficticios**.
- El bloque 1 se basa en el enunciado general; falta `Entornos_1DAM_Analisis_y_Planificacion.pdf`.
- Responsables y fechas de las tareas del Kanban pendientes de asignación.

## Comprobaciones disponibles

```
py scripts/generar_datos.py       # regenera el xlsx y comprueba claves, referencias y reglas
py scripts/generar_diagramas.py   # regenera los .drawio
```
