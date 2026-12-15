# Bloque 3 · Reglas de negocio

Exactamente tres reglas, una por categoría exigida. **Estado: diseñadas, NO implementadas ni probadas en AppSheet** (ver `../bloque-2/configuracion-appsheet.md`, que contiene las expresiones y dónde pegarlas). No hay cuarta regla.

## Regla 1 · Validación / restricción — asignación de repartidor

**Enunciado.** Un paquete grande no puede asignarse a un repartidor con moto, y todo envío debe asignarse a un repartidor activo que cubra la zona de destino.

**Mecanismo.** *Valid If* de `Envios.RepartidorID`: el desplegable solo ofrece repartidores válidos y la app rechaza cualquier otro.

```
IF([Tamano] = "Grande",
   INTERSECT([ZonaID].[Related Coberturas].[RepartidorID],
             SELECT(Repartidores[RepartidorID], AND([Activo], [Vehiculo] = "Furgoneta"))),
   INTERSECT([ZonaID].[Related Coberturas].[RepartidorID],
             SELECT(Repartidores[RepartidorID], [Activo])))
```

**Limitación a tener en cuenta.** Valid If se aplica en formularios de la app; editar directamente la hoja de cálculo la salta. Si se cambian `Tamano` o `ZonaID` después de elegir repartidor, AppSheet revalida al guardar.

## Regla 2 · Cálculo automático — precio

**Enunciado.** Precio = tarifa base de la zona × multiplicador del tamaño.

| Tamaño | Multiplicador |
|---|---|
| Pequeño | 1,0 |
| Mediano | 1,5 |
| Grande | 2,5 |

```
[ZonaID].[TarifaBase] * SWITCH([Tamano], "Pequeño", 1, "Mediano", 1.5, "Grande", 2.5, 1)
```

> **Tarifas ficticias de ejemplo, pendientes de validar con el cliente** (Centro 3,50 €, Norte/Sur 4,50 €, Este/Oeste 5,00 €, Polígono 6,00 €).

Ejemplos: Centro pequeño = 3,50 € · Norte mediano = 6,75 € · Polígono grande = 15,00 €.

## Regla 3 · Cambio de estado

Flujo: **Recogido → En reparto → Entregado** o **Incidencia**.

| Desde | Acción | Hasta | Condición del botón |
|---|---|---|---|
| (alta) | Registrar envío | Recogido | valor inicial |
| Recogido | Iniciar reparto | En reparto | `[Estado] = "Recogido"` |
| En reparto | Marcar entregado | Entregado | `[Estado] = "En reparto"` |
| En reparto | Registrar incidencia (con foto) | Incidencia | `[Estado] = "En reparto"` |

El campo `Estado` no es editable a mano, de modo que las únicas transiciones posibles son las de la tabla. Entregado e Incidencia son estados finales en este alcance.
