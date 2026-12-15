# Bloque 4 · Pruebas de caja negra (plantilla)

**Estado: NINGUNA PRUEBA EJECUTADA.** Esta es la plantilla para que **otra pareja** pruebe la app sin conocer cómo están configuradas las reglas. Las columnas *Resultado obtenido* y *Estado* las rellena esa pareja; mientras estén vacías, el estado es **Pendiente**. No sustituyen la revisión de la otra pareja.

- Pareja probadora: ______ · Fecha: ______ · App/versión probada: ______
- Estado posible: **Correcto** / **Error** / Pendiente (aún sin ejecutar)
- Datos de entrada: ficticios de `datos/RayoLocal.xlsx`. Antes de empezar, poner la fecha de los envíos «de hoy» a la fecha real (ver `../bloque-2/configuracion-appsheet.md`).

| ID | Tipo | Acción | Datos de entrada | Resultado esperado | Resultado obtenido | Estado |
|---|---|---|---|---|---|---|
| CN-01 | Normal | Registrar un envío completo | Cliente CLI-01, destinatario «Ana Torres», origen y destino cualquiera, zona Centro, tamaño Pequeño, repartidor REP-01 | Se guarda con estado «Recogido», precio 3,50 € e ID nuevo; aparece en la lista | | Pendiente |
| CN-02 | Incorrecto | Guardar un envío sin dirección de destino | Igual que CN-01 pero destino vacío | La app indica que el destino es obligatorio y no guarda | | Pendiente |
| CN-03 | Incorrecto (regla 1) | Asignar paquete grande a una moto | Tamaño Grande, zona Sur, repartidor REP-03 (moto) | REP-03 no se puede elegir / la app rechaza con mensaje claro | | Pendiente |
| CN-04 | Normal (regla 1) | Asignar paquete grande a furgoneta de la zona | Tamaño Grande, zona Sur, repartidor REP-02 (furgoneta) | Se acepta y se guarda | | Pendiente |
| CN-05 | Incorrecto (regla 1) | Asignar repartidor que no cubre la zona | Tamaño Pequeño, zona Este, repartidor REP-01 | La app lo rechaza (REP-01 no cubre Este) | | Pendiente |
| CN-06 | Límite (regla 1) | Asignar repartidor inactivo | Tamaño Pequeño, zona Sur, repartidor REP-08 (inactivo) | REP-08 no aparece como opción | | Pendiente |
| CN-07 | Normal (regla 2) | Comprobar precio calculado | Zona Norte, tamaño Mediano | Precio 6,75 € | | Pendiente |
| CN-08 | Límite (regla 2) | Comprobar precio máximo y que no se edita a mano | Zona Polígono industrial, tamaño Grande; intentar editar el precio | Precio 15,00 € y el campo no es editable | | Pendiente |
| CN-09 | Normal (regla 3) | Flujo completo de estados | Envío en «Recogido» → Iniciar reparto → Marcar entregado | Pasa a «En reparto» y luego a «Entregado» | | Pendiente |
| CN-10 | Incorrecto (regla 3) | Intentar entregar un envío recién recogido | Envío en «Recogido» | No existe el botón «Marcar entregado» | | Pendiente |
| CN-11 | Normal | Registrar incidencia con foto | Envío «En reparto», tipo «Destinatario ausente», foto adjunta | Se crea la incidencia con la foto y el envío pasa a «Incidencia» | | Pendiente |
| CN-12 | Incorrecto | Guardar incidencia sin tipo | Formulario de incidencia con tipo vacío | La app indica que el tipo es obligatorio | | Pendiente |
| CN-13 | Normal | «Mis envíos de hoy» | Entrar como un repartidor con envíos de hoy | Solo aparecen sus envíos de hoy | | Pendiente |
| CN-14 | Límite | «Mis envíos de hoy» sin envíos | Entrar como repartidor sin envíos hoy | Lista vacía sin error | | Pendiente |
| CN-15 | Normal | Mapa de entregas del día | Abrir la vista Mapa | Un marcador por destino de los envíos de hoy; ninguno de otros días | | Pendiente |

Cobertura: alta y validación de formulario (CN-01/02), regla 1 (CN-03–06), regla 2 (CN-07/08), regla 3 (CN-09–12), vistas adicionales (CN-13–15). Son 15 casos; el mínimo exigido es 5.

Los errores que se detecten al ejecutarlas se anotan en `incidencias.md`.
