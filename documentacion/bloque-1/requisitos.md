# Bloque 1 · Requisitos — Mensajería Rayo Local

> **Estado del documento: BORRADOR.** Redactado a partir de la ficha del cliente 04 del enunciado (`Proyecto_AppSheet_1DAM.pdf`). Ningún requisito ha sido validado con el profesor ni con el cliente; el alcance final debe acordarse en clase (el enunciado lo exige).

## 1. Problema del cliente

Mensajería Rayo Local tiene 8 repartidores (moto y furgoneta) y entrega paquetes de comercios de la zona. Hoy:

- los envíos se asignan por WhatsApp,
- los clientes no saben dónde está su paquete,
- las incidencias (ausente, dirección incorrecta) se pierden.

Contacto: Sergio Vidal, gerente.

## 2. Usuarios

| Usuario | Qué hace con la app |
|---|---|
| Gerente (oficina) | Registra y asigna envíos, consulta estados, ve el mapa y las incidencias, mantiene clientes, repartidores y zonas. |
| Repartidor | Ve sus envíos del día, cambia el estado de cada envío y registra incidencias con foto. |

El **comercio cliente** no usa la app: el gerente responde a sus consultas. Dar acceso directo al cliente exigiría filtros por usuario, que el enunciado trata como mejora opcional. *(Decisión propuesta, pendiente de confirmar.)*

## 3. Alcance

**Incluye:** registrar envíos (origen, destino, tamaño), asignar repartidor según zona, seguir el estado, registrar incidencias con foto, mapa de entregas del día, «Mis envíos de hoy», precio automático.

**Queda fuera:** notificaciones o avisos a clientes, automatizaciones, seguimiento GPS en tiempo real, facturación, acceso de los comercios a la app, dashboards y gráficos.

El «panel de incidencias» de la ficha **no se incluye** salvo que el profesor lo acuerde; las incidencias se consultan desde el detalle del envío y desde la lista de incidencias necesaria para registrarlas.

## 4. Requisitos funcionales

| Código | Descripción | Versión | Estado |
|---|---|---|---|
| RF-01 | Registrar un envío con cliente, dirección de origen, dirección de destino, destinatario, zona y tamaño (pequeño, mediano, grande). | 0.1 | Propuesto |
| RF-02 | Asignar cada envío a un repartidor que cubra la zona de destino. | 0.1 | Propuesto |
| RF-03 | Impedir que un paquete grande se asigne a un repartidor con moto (solo furgoneta). | 0.1 | Propuesto |
| RF-04 | Calcular automáticamente el precio según zona y tamaño. | 0.1 | Propuesto |
| RF-05 | Gestionar el estado: Recogido → En reparto → Entregado o Incidencia, sin saltos no permitidos. | 0.1 | Propuesto |
| RF-06 | Consultar el estado de los envíos. | 0.1 | Propuesto |
| RF-07 | Registrar una incidencia de un envío con tipo, descripción y fotografía. | 0.1 | Propuesto |
| RF-08 | Ver en un mapa las entregas del día. | 0.1 | Propuesto |
| RF-09 | «Mis envíos de hoy»: cada repartidor ve solo sus envíos del día. | 0.1 | Propuesto |
| RF-10 | Mantener los datos de clientes, repartidores, zonas y las zonas que cubre cada repartidor. | 0.1 | Propuesto |

## 5. Requisitos no funcionales

| Código | Descripción | Justificación | Estado |
|---|---|---|---|
| RNF-01 | La app se usa desde el móvil (AppSheet). | Los repartidores trabajan en la calle. | Propuesto |
| RNF-02 | Nombres, botones y mensajes en castellano; fechas `dd/mm/aaaa` y precios en euros. | Exigido por el enunciado. | Exigido |
| RNF-03 | Los datos viven en Google Sheets y la app se construye en AppSheet. | Restricción tecnológica del enunciado. | Exigido |
| RNF-04 | Solo datos ficticios (sin personas ni direcciones reales). | Exigido por el enunciado. | Exigido |
| RNF-05 | La app se puede abrir y probar con las cuentas del centro. | Exigido por el enunciado. | Exigido |
| RNF-06 | Interfaz sencilla: pocas pantallas y acciones con un solo botón. | Los repartidores no son personal técnico. | Propuesto |

## 6. Reglas de negocio asociadas

Las tres reglas obligatorias (validación RF-03/RF-02, cálculo RF-04, cambio de estado RF-05) se detallan en `../bloque-3/reglas-negocio.md`.

## 7. Cuestiones abiertas (a acordar con el profesor / cliente)

1. ¿Entra el panel de incidencias en la versión final?
2. ¿Tiene el cliente tarifas reales? Mientras tanto se usan tarifas **ficticias**.
3. ¿La foto de la incidencia es obligatoria? Se propone opcional.
4. Reparto de tareas y límite de trabajo en curso del tablero (ver `kanban.md`).
5. No se ha localizado en el equipo el documento `Entornos_1DAM_Analisis_y_Planificacion.pdf`; los entregables del bloque 1 se han tomado del enunciado general.
