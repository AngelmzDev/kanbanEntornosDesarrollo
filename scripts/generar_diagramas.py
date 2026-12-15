"""Genera los 5 diagramas UML editables (Draw.io) en diagramas/.
Script auxiliar del repositorio. Uso: py scripts/generar_diagramas.py
"""
from pathlib import Path
from xml.sax.saxutils import quoteattr

OUT = Path(__file__).resolve().parent.parent / "diagramas"

BOX = "rounded=0;whiteSpace=wrap;html=1;fillColor=#fff2cc;strokeColor=#d6b656;"
ACT = "rounded=1;whiteSpace=wrap;html=1;arcSize=30;fillColor=#dae8fc;strokeColor=#6c8ebf;"
DEC = "rhombus;whiteSpace=wrap;html=1;fillColor=#fff2cc;strokeColor=#d6b656;"
CLS = "verticalAlign=top;align=left;overflow=fill;html=1;whiteSpace=wrap;fillColor=#fff2cc;strokeColor=#d6b656;spacingLeft=4;"


class D:
    def __init__(self, nombre):
        self.nombre, self.celdas, self.n = nombre, [], 1

    def _id(self):
        self.n += 1
        return f"c{self.n}"

    def v(self, x, y, w, h, texto, estilo, parent="1"):
        i = self._id()
        self.celdas.append(
            f'<mxCell id="{i}" value={quoteattr(texto)} style={quoteattr(estilo)} vertex="1" parent="{parent}">'
            f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
        return i

    def e(self, a, b, texto="", estilo="endArrow=block;html=1;", pts=None):
        i = self._id()
        p = ""
        if pts:
            p = '<Array as="points">' + "".join(f'<mxPoint x="{x}" y="{y}"/>' for x, y in pts) + "</Array>"
        self.celdas.append(
            f'<mxCell id="{i}" value={quoteattr(texto)} style={quoteattr(estilo + "edgeStyle=orthogonalEdgeStyle;" if pts else estilo)} edge="1" parent="1" source="{a}" target="{b}">'
            f'<mxGeometry relative="1" as="geometry">{p}</mxGeometry></mxCell>')
        return i

    def lib(self, p1, p2, texto="", estilo="endArrow=block;html=1;"):
        """Arista sin extremos conectados (para secuencia)."""
        i = self._id()
        self.celdas.append(
            f'<mxCell id="{i}" value={quoteattr(texto)} style={quoteattr(estilo)} edge="1" parent="1">'
            f'<mxGeometry relative="1" as="geometry"><mxPoint x="{p1[0]}" y="{p1[1]}" as="sourcePoint"/>'
            f'<mxPoint x="{p2[0]}" y="{p2[1]}" as="targetPoint"/></mxGeometry></mxCell>')

    def asoc(self, a, b, ma, mb, texto=""):
        """Asociacion UML con multiplicidades en cada extremo."""
        i = self.e(a, b, texto, "endArrow=none;html=1;")
        for x, m in ((-0.8, ma), (0.8, mb)):
            j = self._id()
            self.celdas.append(
                f'<mxCell id="{j}" value={quoteattr(m)} style="edgeLabel;html=1;align=center;verticalAlign=middle;resizable=0;points=[];fontStyle=1;" vertex="1" connectable="0" parent="{i}">'
                f'<mxGeometry x="{x}" relative="1" as="geometry"><mxPoint y="-12" as="offset"/></mxGeometry></mxCell>')

    def guardar(self, fichero, w=1400, h=900):
        xml = (f'<mxfile host="app.diagrams.net"><diagram id="{fichero}" name={quoteattr(self.nombre)}>'
               f'<mxGraphModel dx="1200" dy="800" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="{w}" pageHeight="{h}" math="0" shadow="0">'
               f'<root><mxCell id="0"/><mxCell id="1" parent="0"/>' + "".join(self.celdas) +
               '</root></mxGraphModel></diagram></mxfile>')
        (OUT / fichero).write_text(xml, encoding="utf-8")
        print("OK", fichero)


def clase(d, x, y, w, nombre, attrs, ops=()):
    lineas = [f"<b>{nombre}</b>", "<hr>"] + [a for a in attrs]
    if ops:
        lineas += ["<hr>"] + list(ops)
    h = 30 + 18 * (len(attrs) + len(ops)) + (14 if ops else 0)
    html = "<br>".join(lineas).replace("<br><hr><br>", "<hr>")
    return d.v(x, y, w, h, html, CLS)


# ---------------------------------------------------------------- casos de uso
def casos_de_uso():
    d = D("Casos de uso")
    d.v(230, 20, 640, 800, "Sistema: App Mensajería Rayo Local (AppSheet)",
        "rounded=1;whiteSpace=wrap;html=1;verticalAlign=top;fontStyle=1;fillColor=none;strokeColor=#666666;arcSize=2;")
    ger = d.v(60, 330, 40, 70, "Gerente", "shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;html=1;outlineConnect=0;")
    rep = d.v(1000, 330, 40, 70, "Repartidor", "shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;html=1;outlineConnect=0;")
    U = "ellipse;whiteSpace=wrap;html=1;fillColor=#dae8fc;strokeColor=#6c8ebf;"
    mant = d.v(260, 60, 220, 55, "Mantener clientes, repartidores y zonas", U)
    reg = d.v(260, 160, 220, 55, "Registrar envío", U)
    asig = d.v(260, 260, 220, 55, "Asignar repartidor según zona", U)
    prec = d.v(260, 360, 220, 55, "Calcular precio", U)
    cons = d.v(260, 470, 220, 55, "Consultar estado de los envíos", U)
    mapa = d.v(260, 570, 220, 55, "Ver mapa de entregas del día", U)
    mis = d.v(620, 120, 220, 55, "Ver mis envíos de hoy", U)
    est = d.v(620, 270, 220, 55, "Actualizar estado del envío", U)
    inc = d.v(620, 420, 220, 55, "Registrar incidencia con foto", U)
    pan = d.v(620, 570, 220, 55, "Consultar incidencias", U)
    A = "endArrow=none;html=1;"
    for u in (mant, reg, cons, mapa, pan):
        d.e(ger, u, "", A)
    for u in (mis, est, inc):
        d.e(rep, u, "", A)
    d.e(rep, pan, "", A)
    I = "endArrow=open;dashed=1;html=1;"
    d.e(reg, asig, "«include»", I)
    d.e(reg, prec, "«include»", I)
    d.e(inc, est, "«extend»", I)
    d.v(250, 650, 560, 130,
        "<b>Notas</b><br>«include»: registrar un envío siempre exige asignar repartidor y calcular el precio.<br>"
        "«extend»: la incidencia solo ocurre cuando un envío en reparto no puede entregarse.<br>"
        "El cliente (comercio) no usa la app: el gerente atiende sus consultas (alcance a confirmar con el profesor).",
        "text;html=1;align=left;verticalAlign=top;whiteSpace=wrap;fontSize=11;")
    d.guardar("casos-de-uso.drawio", 1100, 850)


# ---------------------------------------------------------------- clases
def clases():
    d = D("Clases")
    cli = clase(d, 30, 220, 230, "Cliente", ["- clienteId : String", "- nombre : String", "- telefono : String",
                                                "- email : String", "- direccion : String"])
    env = clase(d, 400, 150, 300, "Envio",
                ["- envioId : String", "- direccionOrigen : String", "- direccionDestino : String",
                 "- destinatario : String", "- telefonoDestinatario : String", "- tamano : Tamano",
                 "- fechaEnvio : Date", "- estado : Estado", "- precio : Decimal"],
                ["+ calcularPrecio() : Decimal", "+ cambiarEstado(nuevo : Estado) : Boolean"])
    inc = clase(d, 400, 520, 300, "Incidencia",
                ["- incidenciaId : String", "- tipo : TipoIncidencia", "- descripcion : String",
                 "- foto : Image", "- fechaHora : DateTime", "- resuelta : Boolean"])
    zon = clase(d, 830, 30, 250, "Zona", ["- zonaId : String", "- nombre : String", "- tarifaBase : Decimal",
                                          "- activa : Boolean"])
    rep = clase(d, 830, 330, 250, "Repartidor",
                ["- repartidorId : String", "- nombre : String", "- telefono : String", "- email : String",
                 "- vehiculo : Vehiculo", "- matricula : String", "- activo : Boolean"],
                ["+ puedeLlevar(t : Tamano) : Boolean"])
    cob = clase(d, 1200, 220, 170, "Cobertura", ["- coberturaId : String"])
    d.asoc(cli, env, "1", "0..*", "solicita")
    d.asoc(zon, env, "1", "0..*", "destino en")
    d.asoc(rep, env, "1", "0..*", "reparte")
    d.asoc(env, inc, "1", "0..*", "registra")
    d.asoc(rep, cob, "1", "0..*")
    d.asoc(zon, cob, "1", "0..*")
    d.v(30, 520, 330, 170,
        "<b>Tipos enumerados</b><br>Tamano = {Pequeño, Mediano, Grande}<br>Estado = {Recogido, En reparto, Entregado, Incidencia}<br>"
        "Vehiculo = {Moto, Furgoneta}<br>TipoIncidencia = {Destinatario ausente, Dirección incorrecta, Paquete dañado, Entrega rechazada, Otra}<br><br>"
        "<b>Cobertura</b> conecta Repartidor y Zona (N:M).",
        "text;html=1;align=left;verticalAlign=top;whiteSpace=wrap;fontSize=11;")
    d.guardar("clases.drawio", 1500, 800)


# ---------------------------------------------------------------- actividad
def actividad():
    d = D("Actividad")
    d.v(20, 20, 380, 1010, "Gerente", "swimlane;html=1;startSize=24;fillColor=none;strokeColor=#666666;")
    d.v(400, 20, 400, 1010, "Repartidor", "swimlane;html=1;startSize=24;fillColor=none;strokeColor=#666666;")
    ini = d.v(200, 60, 30, 30, "", "ellipse;fillColor=#000000;html=1;")
    a1 = d.v(110, 120, 210, 50, "Registrar envío: cliente, origen, destino, zona y tamaño", ACT)
    a2 = d.v(110, 205, 210, 50, "Elegir repartidor", ACT)
    dc = d.v(110, 290, 210, 90, "¿Repartidor válido? (zona cubierta, activo y furgoneta si es grande)", DEC)
    er = d.v(20, 410, 150, 50, "Mostrar mensaje de error", ACT)
    a3 = d.v(215, 410, 190, 50, "Calcular precio (zona × tamaño)", ACT)
    a4 = d.v(215, 495, 190, 50, "Guardar envío con estado «Recogido»", ACT)
    b1 = d.v(520, 280, 190, 50, "Ver «Mis envíos de hoy»", ACT)
    b2 = d.v(520, 365, 190, 50, "Marcar «En reparto»", ACT)
    b3 = d.v(520, 450, 190, 50, "Intentar la entrega", ACT)
    dc2 = d.v(520, 535, 190, 80, "¿Se ha entregado?", DEC)
    b4 = d.v(440, 665, 150, 50, "Marcar «Entregado»", ACT)
    b5 = d.v(640, 665, 150, 50, "Registrar incidencia con foto", ACT)
    b6 = d.v(640, 755, 150, 50, "Estado pasa a «Incidencia»", ACT)
    f1 = d.v(500, 870, 30, 30, "", "ellipse;shape=endState;fillColor=#000000;html=1;")
    f2 = d.v(700, 870, 30, 30, "", "ellipse;shape=endState;fillColor=#000000;html=1;")
    d.e(ini, a1); d.e(a1, a2); d.e(a2, dc)
    d.e(dc, er, "No"); d.e(dc, a3, "Sí")
    d.e(er, a2, "", "endArrow=block;html=1;", pts=[(95, 230)])
    d.e(a3, a4); d.e(a4, b1); d.e(b1, b2); d.e(b2, b3); d.e(b3, dc2)
    d.e(dc2, b4, "Sí"); d.e(dc2, b5, "No"); d.e(b5, b6); d.e(b4, f1); d.e(b6, f2)
    d.guardar("actividad.drawio", 850, 1050)


# ---------------------------------------------------------------- estados
def estados():
    d = D("Estados de un envío")
    ini = d.v(60, 190, 30, 30, "", "ellipse;fillColor=#000000;html=1;")
    S = "rounded=1;whiteSpace=wrap;html=1;arcSize=40;fillColor=#dae8fc;strokeColor=#6c8ebf;fontStyle=1;"
    rec = d.v(170, 170, 140, 70, "Recogido", S)
    rep = d.v(430, 170, 140, 70, "En reparto", S)
    ent = d.v(720, 70, 140, 70, "Entregado", S)
    inc = d.v(720, 270, 140, 70, "Incidencia", S)
    f1 = d.v(930, 85, 30, 30, "", "ellipse;shape=endState;fillColor=#000000;html=1;")
    f2 = d.v(930, 285, 30, 30, "", "ellipse;shape=endState;fillColor=#000000;html=1;")
    d.e(ini, rec, "Registrar envío")
    d.e(rec, rep, "Marcar en reparto")
    d.e(rep, ent, "Marcar entregado")
    d.e(rep, inc, "Registrar incidencia (con foto)")
    d.e(ent, f1); d.e(inc, f2)
    d.v(60, 400, 800, 90,
        "Transiciones no permitidas (el campo Estado no es editable a mano; solo se cambia con las acciones): "
        "Recogido → Entregado, Recogido → Incidencia, y cualquier salida desde Entregado o Incidencia.",
        "text;html=1;align=left;verticalAlign=top;whiteSpace=wrap;fontSize=12;")
    d.guardar("estados.drawio", 1100, 600)


# ---------------------------------------------------------------- secuencia
def secuencia():
    d = D("Secuencia: registrar incidencia")
    xs = {"rep": 120, "app": 420, "hoja": 720}
    nombres = {"rep": "Repartidor", "app": "App AppSheet", "hoja": "Google Sheets"}
    for k, x in xs.items():
        d.v(x - 70, 20, 140, 40, nombres[k], BOX)
        d.lib((x, 60), (x, 700), "", "endArrow=none;dashed=1;html=1;")
    y = 110

    def m(a, b, t, ret=False):
        nonlocal y
        d.lib((xs[a], y), (xs[b], y), t, "endArrow=open;html=1;" + ("dashed=1;" if ret else "endFill=1;endArrow=block;"))
        y += 55

    m("rep", "app", "1: abrir detalle del envío (estado «En reparto»)")
    m("app", "hoja", "2: leer Envios")
    m("hoja", "app", "3: datos del envío", True)
    m("app", "rep", "4: mostrar detalle y botón «Registrar incidencia»", True)
    m("rep", "app", "5: pulsar «Registrar incidencia»")
    m("app", "rep", "6: formulario con el envío ya seleccionado", True)
    m("rep", "app", "7: tipo, descripción y foto → Guardar")
    d.v(470, y - 25, 330, 40, "[falta el tipo] la app indica que es obligatorio y no guarda",
        "text;html=1;align=left;fontSize=11;fontStyle=2;")
    y += 25
    m("app", "hoja", "8: añadir fila en Incidencias")
    m("app", "hoja", "9: Envios.Estado = «Incidencia»")
    m("hoja", "app", "10: confirmación", True)
    m("app", "rep", "11: mostrar el envío en estado «Incidencia»", True)
    d.guardar("secuencia.drawio", 900, 780)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    casos_de_uso(); clases(); actividad(); estados(); secuencia()
