# Bloque 4 · Análisis de una regla (adaptación de caja blanca)

**Regla elegida:** restricción de asignación de repartidor (regla 1): un paquete grande solo puede llevarlo un repartidor con furgoneta, y el repartidor debe estar activo y cubrir la zona.

**Estado:** el análisis se ha hecho sobre la **expresión propuesta**; **no se ha ejecutado en AppSheet** y no hay captura de la configuración real. Al implementarla hay que (1) pegar aquí la expresión realmente usada si difiere y (2) rellenar la columna «Resultado obtenido».

## 1. Expresión (Valid If de `Envios.RepartidorID`)

```
IF([Tamano] = "Grande",
   INTERSECT([ZonaID].[Related Coberturas].[RepartidorID],
             SELECT(Repartidores[RepartidorID], AND([Activo], [Vehiculo] = "Furgoneta"))),
   INTERSECT([ZonaID].[Related Coberturas].[RepartidorID],
             SELECT(Repartidores[RepartidorID], [Activo])))
```

Captura de la configuración real: **PENDIENTE** (`documentacion/bloque-4/capturas/`).

## 2. Qué evalúa

| Condición | Significado |
|---|---|
| C1 `[Tamano] = "Grande"` | decide qué rama se aplica |
| C2 repartidor cubre `[ZonaID]` | su ID está entre los de «Related Coberturas» de la zona |
| C3 `[Activo]` | el repartidor está disponible |
| C4 `[Vehiculo] = "Furgoneta"` | solo se exige si el paquete es grande |

Resultado: la lista de repartidores válidos. Un repartidor se **acepta** si está en la lista y se **rechaza** si no.

- Rama grande: acepta si C2 ∧ C3 ∧ C4.
- Rama no grande: acepta si C2 ∧ C3 (moto o furgoneta).

## 3. Casos para cubrir las ramas

| Caso | Tamaño | Zona | Repartidor (vehículo, estado) | Resultado esperado | Motivo | Resultado obtenido |
|---|---|---|---|---|---|---|
| R1-A1 | Grande | Sur | REP-02 (Furgoneta, activo, cubre Sur) | **Se acepta** | Cumple C2, C3 y C4 | Pendiente |
| R1-A2 | Grande | Sur | REP-03 (Moto, activo, cubre Sur) | **Se rechaza** | Grande exige furgoneta: falla C4 | Pendiente |
| R1-A3 | Grande | Centro | REP-05 (Furgoneta, activo, no cubre Centro) | **Se rechaza** | Falla C2 | Pendiente |
| R1-A4 | Grande | Sur | REP-08 (Moto, inactivo, cubre Sur) | **Se rechaza** | Falla C3 y C4 | Pendiente |
| R1-B1 | Pequeño | Este | REP-04 (Moto, activo, cubre Este) | **Se acepta** | Rama no grande: una moto basta | Pendiente |
| R1-B2 | Mediano | Sur | REP-07 (Furgoneta, activo, cubre Sur) | **Se acepta** | Una furgoneta también puede llevar paquetes no grandes | Pendiente |
| R1-B3 | Mediano | Norte | REP-04 (Moto, activo, no cubre Norte) | **Se rechaza** | Falla C2 | Pendiente |
| R1-B4 | Pequeño | Sur | REP-08 (Moto, inactivo, cubre Sur) | **Se rechaza** | Falla C3 | Pendiente |

Cobertura de ramas: la rama «grande» con resultado aceptado (A1) y rechazado por cada condición (A2, A3, A4), y la rama «no grande» aceptada (B1, B2) y rechazada por cada condición (B3, B4). Todos los datos existen en `datos/RayoLocal.xlsx`.

## 4. Conclusión

*Pendiente de ejecutar los casos y anotar los resultados reales.*
