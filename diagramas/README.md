# Diagramas UML

Los ficheros editables son los `.drawio` de esta carpeta (se abren en https://app.diagrams.net o en Draw.io Desktop). Debajo hay una versión Mermaid de cada uno para verlos directamente en GitHub. Las dos versiones representan lo mismo; si se cambia una, hay que actualizar la otra.

> Los `.drawio` se han generado con `scripts/generar_diagramas.py` y su XML es válido, pero **no se ha podido comprobar visualmente el aspecto** en Draw.io desde el entorno de trabajo: ábrelos y ajusta posiciones si algo se solapa.

## 1. Casos de uso (`casos-de-uso.drawio`)

```mermaid
flowchart LR
    G([Gerente])
    R([Repartidor])
    subgraph SIS[App Mensajería Rayo Local]
        U1(Mantener clientes, repartidores y zonas)
        U2(Registrar envío)
        U3(Asignar repartidor según zona)
        U4(Calcular precio)
        U5(Consultar estado de los envíos)
        U6(Ver mapa de entregas del día)
        U7(Consultar incidencias)
        U8(Ver mis envíos de hoy)
        U9(Actualizar estado del envío)
        U10(Registrar incidencia con foto)
    end
    G --- U1 & U2 & U5 & U6 & U7
    R --- U8 & U9 & U10 & U7
    U2 -. include .-> U3
    U2 -. include .-> U4
    U10 -. extend .-> U9
```

## 2. Clases (`clases.drawio`)

```mermaid
classDiagram
    class Cliente {
        -String clienteId
        -String nombre
        -String telefono
        -String email
        -String direccion
    }
    class Zona {
        -String zonaId
        -String nombre
        -Decimal tarifaBase
        -Boolean activa
    }
    class Repartidor {
        -String repartidorId
        -String nombre
        -String telefono
        -String email
        -Vehiculo vehiculo
        -String matricula
        -Boolean activo
        +puedeLlevar(t Tamano) Boolean
    }
    class Cobertura {
        -String coberturaId
    }
    class Envio {
        -String envioId
        -String direccionOrigen
        -String direccionDestino
        -String destinatario
        -String telefonoDestinatario
        -Tamano tamano
        -Date fechaEnvio
        -Estado estado
        -Decimal precio
        +calcularPrecio() Decimal
        +cambiarEstado(nuevo Estado) Boolean
    }
    class Incidencia {
        -String incidenciaId
        -TipoIncidencia tipo
        -String descripcion
        -Image foto
        -DateTime fechaHora
        -Boolean resuelta
    }
    Cliente "1" -- "0..*" Envio : solicita
    Zona "1" -- "0..*" Envio : destino en
    Repartidor "1" -- "0..*" Envio : reparte
    Envio "1" -- "0..*" Incidencia : registra
    Repartidor "1" -- "0..*" Cobertura
    Zona "1" -- "0..*" Cobertura
```

Tipos enumerados: `Tamano` = Pequeño, Mediano, Grande · `Estado` = Recogido, En reparto, Entregado, Incidencia · `Vehiculo` = Moto, Furgoneta · `TipoIncidencia` = Destinatario ausente, Dirección incorrecta, Paquete dañado, Entrega rechazada, Otra.

## 3. Actividad (`actividad.drawio`) — registrar y entregar un envío

```mermaid
flowchart TD
    I((Inicio)) --> A1[Gerente: registrar envío con cliente, origen, destino, zona y tamaño]
    A1 --> A2[Elegir repartidor]
    A2 --> D1{¿Repartidor válido? zona cubierta, activo y furgoneta si es grande}
    D1 -- No --> E[Mostrar mensaje de error] --> A2
    D1 -- Sí --> A3[Calcular precio zona × tamaño]
    A3 --> A4[Guardar envío en estado Recogido]
    A4 --> B1[Repartidor: ver Mis envíos de hoy]
    B1 --> B2[Marcar En reparto]
    B2 --> B3[Intentar la entrega]
    B3 --> D2{¿Entregado?}
    D2 -- Sí --> B4[Marcar Entregado] --> F1((Fin))
    D2 -- No --> B5[Registrar incidencia con foto] --> B6[Estado pasa a Incidencia] --> F2((Fin))
```

## 4. Estados (`estados.drawio`) — ciclo de vida de un envío

```mermaid
stateDiagram-v2
    state "En reparto" as EnReparto
    [*] --> Recogido : Registrar envío
    Recogido --> EnReparto : Iniciar reparto
    EnReparto --> Entregado : Marcar entregado
    EnReparto --> Incidencia : Registrar incidencia con foto
    Entregado --> [*]
    Incidencia --> [*]
```

## 5. Secuencia (`secuencia.drawio`) — registrar una incidencia

```mermaid
sequenceDiagram
    actor Rep as Repartidor
    participant App as App AppSheet
    participant H as Google Sheets
    Rep->>App: abrir detalle del envío (En reparto)
    App->>H: leer Envios
    H-->>App: datos del envío
    App-->>Rep: detalle y botón Registrar incidencia
    Rep->>App: pulsar Registrar incidencia
    App-->>Rep: formulario con el envío ya elegido
    Rep->>App: tipo, descripción y foto, Guardar
    alt falta el tipo
        App-->>Rep: campo obligatorio, no guarda
    else datos válidos
        App->>H: añadir fila en Incidencias
        App->>H: Envios.Estado = Incidencia
        H-->>App: confirmación
        App-->>Rep: envío en estado Incidencia
    end
```

## Coherencia con la app

Los diagramas de actividad, estados y secuencia describen la configuración **prevista** (`documentacion/bloque-2/configuracion-appsheet.md`). Hay que contrastarlos con la app real cuando exista (tarea T14).

