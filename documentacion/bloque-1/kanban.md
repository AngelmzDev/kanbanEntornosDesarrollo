# Bloque 1 · Tablero Kanban

**Estado real: el tablero de GitHub Projects NO está creado todavía.** En el entorno de trabajo no hay `gh` autenticado ni acceso a GitHub (el conector falló). Lo que sí existe es la definición completa de las tareas (`scripts/tareas-kanban.csv`) y un script que las convierte en issues. Cuando exista el tablero, pegar aquí su enlace:

- Enlace al tablero: **PENDIENTE**
- Captura del tablero: **PENDIENTE**

## Cómo crearlo (intervención manual imprescindible)

1. `gh auth login` y crear el repositorio privado: `gh repo create RayoLocal --private --source . --push`
2. `pwsh scripts/crear-kanban.ps1 -Repo USUARIO/RayoLocal` (crea las etiquetas y 18 issues).
3. En GitHub: *Projects → New project → Board*. Dejar las columnas **Pendiente**, **En proceso** y **Terminado** (renombrar *Todo / In Progress / Done*). Añadir los issues al proyecto.
4. Invitar a la pareja como colaboradora y comprobar que ambos pueden mover tarjetas.

## Columnas

| Columna | Significado |
|---|---|
| Pendiente | Tarea definida que todavía no se ha empezado. |
| En proceso | Alguien está trabajando en ella (incluye las bloqueadas). |
| Terminado | Cumple su criterio de cierre y otra persona lo ha comprobado. |

## Límite de trabajo en curso (WIP)

**Propuesta del equipo (pendiente de acordar):** máximo **2 tarjetas** en *En proceso* a la vez (una por integrante). Una tarea bloqueada sigue contando.

## Reglas para mover tarjetas

1. **Pendiente → En proceso:** solo si hay hueco en el límite, la tarea no tiene dependencias sin terminar y tiene responsable.
2. **En proceso → Terminado:** solo cuando se cumple el criterio de cierre **y lo ha comprobado la otra persona** de la pareja.
3. Si la comprobación falla, la tarjeta vuelve a *En proceso* con un comentario que explica qué corregir.
4. Se coge primero la tarea pendiente de mayor prioridad cuyas dependencias estén terminadas.
5. Nadie marca como terminada una tarea que no ha hecho realmente.

## Gestión de bloqueos

- Se marca la tarjeta con la etiqueta `bloqueada` y se escribe en un comentario la causa y qué se necesita.
- Se anota quién va a resolverlo; si la causa es externa (profesor, permisos de AppSheet), se anota a quién se pregunta.
- Al resolverse se quita la etiqueta y se comenta cómo se resolvió.
- Revisión del tablero al inicio de cada sesión de trabajo: primero tarjetas cercanas a terminar, luego las bloqueadas, luego las más antiguas.

## Tareas

Todas figuran como **Pendiente**, sin responsable (no se asignan personas sin que la pareja lo decida) y sin fechas (las fija el profesor en Classroom). El documento los proyecta del CSV:

| Id | Tarea | Criterio de cierre | Depende de | Bloque |
|---|---|---|---|---|
| T01 | Acordar con el profesor el alcance final | Alcance anotado y revisado | — | 1 |
| T02 | Revisar y validar requisitos e historias | Ambos han revisado | T01 | 1 |
| T03 | Revisar criterios de aceptación | Cada HU con criterio normal e incorrecto/límite | T02 | 1 |
| T04 | Revisar el diagrama de casos de uso | Se abre y coincide con las historias | T02 | 1 |
| T05 | Crear el tablero y publicar reglas | Tablero accesible a ambos | — | 1 |
| T06 | Revisar modelo de datos y diagrama de clases | La pareja sabe explicarlos | T02 | 2 |
| T07 | Subir datos a Google Sheets | Enlace compartido funcionando | T06 | 2 |
| T08 | Crear la app en AppSheet y configurar columnas | Sincroniza sin errores | T07 | 2 |
| T09 | Comprobar vistas lista/detalle/formulario | Comprobaciones de la guía superadas | T08 | 2 |
| T10 | Implementar regla de validación de repartidor | CA-02.x superados | T09 | 3 |
| T11 | Implementar cálculo de precio | CA-03.x superados | T09 | 3 |
| T12 | Implementar cambios de estado | CA-05.x y CA-06.x superados | T09 | 3 |
| T13 | Crear vistas mapa y Mis envíos de hoy | CA-04.x y CA-08.x superados | T10 | 3 |
| T14 | Revisar diagramas de actividad, estados y secuencia | Coinciden con la app real | T12 | 3 |
| T15 | Intercambiar la app y ejecutar pruebas | ≥ 5 casos con resultado real | T13 | 4 |
| T16 | Analizar una regla | Ramas ejecutadas y resultados anotados | T10 | 4 |
| T17 | Registrar y corregir errores | Cada error corregido y repetido | T15 | 4 |
| T18 | Preparar la demostración final | Enlaces y permisos comprobados | T17 | 4 |

Bloqueos actuales: ninguno registrado (T05 y T07–T09 dependen de accesos que aún no se han comprobado).
