# Bloque 1 · Criterios de aceptación

Formato: Dado que… / Cuando… / Entonces… Los datos se refieren a `datos/RayoLocal.xlsx` (ficticios). Son criterios **propuestos**; se comprobarán en el bloque 4.

## HU-01 · Registrar un envío

- **CA-01.1 (normal)** Dado que estoy en el formulario de envío, cuando relleno cliente, origen, destino, destinatario, zona, tamaño y repartidor y pulso Guardar, entonces el envío aparece en la lista con estado «Recogido» y un identificador nuevo.
- **CA-01.2 (incorrecto)** Dado que dejo vacío el destino, cuando intento guardar, entonces la app indica que el campo es obligatorio y no guarda el envío.
- **CA-01.3 (límite)** Dado que el envío se crea con fecha de hoy, cuando lo guardo sin tocar la fecha, entonces se guarda con la fecha actual.

## HU-02 · Asignar repartidor según zona

- **CA-02.1 (normal)** Dado un envío pequeño a la zona Norte, cuando abro el desplegable de repartidor, entonces solo aparecen repartidores activos que cubren Norte (REP-01 y REP-05).
- **CA-02.2 (incorrecto)** Dado un envío a la zona Este, cuando intento asignar a REP-01 (que no cubre Este), entonces la app lo rechaza con un mensaje comprensible.
- **CA-02.3 (límite)** Dado un envío a la zona Sur, cuando abro el desplegable, entonces REP-08 (inactivo) no aparece aunque cubra Sur.
- **CA-02.4 (regla grande)** Dado un envío **grande** a la zona Sur, cuando abro el desplegable, entonces solo aparecen repartidores con furgoneta que cubren Sur (REP-02 y REP-07), y nunca uno con moto.

## HU-03 · Precio automático

- **CA-03.1 (normal)** Dado un envío pequeño a Centro (tarifa base 3,50 €), cuando lo guardo, entonces el precio es 3,50 €.
- **CA-03.2 (normal)** Dado un envío grande a Polígono industrial (6,00 €), cuando lo guardo, entonces el precio es 15,00 €.
- **CA-03.3 (incorrecto)** Dado que abro un envío existente, cuando intento editar el precio a mano, entonces el campo no es editable.
- **CA-03.4 (límite)** Dado un envío mediano a Norte (4,50 × 1,5), cuando lo guardo, entonces el precio es 6,75 € con dos decimales.

> Tarifas y multiplicadores son **datos de ejemplo ficticios pendientes de validar**.

## HU-04 · Mis envíos de hoy

- **CA-04.1 (normal)** Dado que soy REP-01 y hoy tengo envíos, cuando abro «Mis envíos de hoy», entonces veo solo mis envíos con fecha de hoy.
- **CA-04.2 (límite)** Dado que no tengo envíos hoy, cuando abro la vista, entonces aparece vacía sin errores.
- **CA-04.3 (incorrecto)** Dado que existen envíos de otros repartidores o de otros días, cuando abro la vista, entonces no aparecen.

## HU-05 · Cambiar el estado

- **CA-05.1 (normal)** Dado un envío «Recogido», cuando pulso «Iniciar reparto», entonces pasa a «En reparto».
- **CA-05.2 (normal)** Dado un envío «En reparto», cuando pulso «Marcar entregado», entonces pasa a «Entregado».
- **CA-05.3 (incorrecto)** Dado un envío «Recogido», cuando busco el botón «Marcar entregado», entonces no está disponible.
- **CA-05.4 (límite)** Dado un envío «Entregado», cuando abro su detalle, entonces no hay ninguna acción de cambio de estado.

## HU-06 · Registrar incidencia con foto

- **CA-06.1 (normal)** Dado un envío «En reparto», cuando pulso «Registrar incidencia», elijo tipo, escribo descripción, hago una foto y guardo, entonces se crea la incidencia vinculada al envío y este pasa a «Incidencia».
- **CA-06.2 (incorrecto)** Dado el formulario de incidencia, cuando intento guardar sin tipo, entonces la app indica que es obligatorio.
- **CA-06.3 (límite)** Dado el formulario de incidencia, cuando guardo sin foto, entonces se guarda igualmente (la foto es opcional, decisión pendiente de confirmar).
- **CA-06.4 (incorrecto)** Dado un envío «Recogido» o «Entregado», cuando busco «Registrar incidencia», entonces el botón no está disponible.

## HU-07 · Consultar el estado

- **CA-07.1 (normal)** Dado que abro la lista de envíos, cuando selecciono ENV-005, entonces el detalle muestra estado «Entregado», repartidor, zona y precio.
- **CA-07.2 (normal)** Dado un envío con incidencia, cuando abro su detalle, entonces veo sus incidencias asociadas.
- **CA-07.3 (límite)** Dado un envío con dos incidencias (ENV-007), cuando abro su detalle, entonces aparecen las dos.

## HU-08 · Mapa de entregas del día

- **CA-08.1 (normal)** Dado que hay envíos con fecha de hoy, cuando abro «Mapa de entregas», entonces veo un marcador por cada dirección de destino de hoy.
- **CA-08.2 (incorrecto)** Dado envíos de otros días, cuando abro el mapa, entonces no aparecen.
- **CA-08.3 (límite)** Dado que hoy no hay envíos, cuando abro el mapa, entonces aparece vacío sin errores.
