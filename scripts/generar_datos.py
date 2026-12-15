"""Genera datos/RayoLocal.xlsx (datos FICTICIOS) y comprueba su integridad.

Script auxiliar del repositorio: no forma parte de la aplicacion AppSheet.
Uso:  py scripts/generar_datos.py
Requiere: openpyxl
"""
from datetime import date, datetime
from pathlib import Path
import sys

from openpyxl import Workbook
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter

SALIDA = Path(__file__).resolve().parent.parent / "datos" / "RayoLocal.xlsx"

# --- Tarifas FICTICIAS de ejemplo (pendientes de validar con el cliente) ---
MULT_TAMANO = {"Pequeño": 1.0, "Mediano": 1.5, "Grande": 2.5}

zonas = [  # ZonaID, Nombre, TarifaBase, Activa
    ("ZON-01", "Centro", 3.50, True),
    ("ZON-02", "Norte", 4.50, True),
    ("ZON-03", "Sur", 4.50, True),
    ("ZON-04", "Este", 5.00, True),
    ("ZON-05", "Oeste", 5.00, True),
    ("ZON-06", "Polígono industrial", 6.00, True),
]

clientes = [  # ClienteID, Nombre, Telefono, Email, Direccion
    ("CLI-01", "Floristería Los Almendros", "600 000 001", "almendros@example.com", "Calle Mayor 12, Madrid"),
    ("CLI-02", "Librería El Rincón", "600 000 002", "rincon@example.com", "Calle de Alcalá 120, Madrid"),
    ("CLI-03", "Ferretería La Tuerca", "600 000 003", "tuerca@example.com", "Avenida de América 45, Madrid"),
    ("CLI-04", "Panadería Horno Viejo", "600 000 004", "hornoviejo@example.com", "Calle de Atocha 33, Madrid"),
    ("CLI-05", "Tienda de Deportes Rápido", "600 000 005", "rapido@example.com", "Calle de Bravo Murillo 90, Madrid"),
    ("CLI-06", "Electrónica Circuito", "600 000 006", "circuito@example.com", "Calle de Toledo 56, Madrid"),
    ("CLI-07", "Muebles Hogar Dulce", "600 000 007", "hogardulce@example.com", "Avenida de Andalucía 210, Madrid"),
    ("CLI-08", "Farmacia Plaza Nueva", "600 000 008", "plazanueva@example.com", "Plaza de España 5, Madrid"),
]

repartidores = [  # RepartidorID, Nombre, Telefono, Email, Vehiculo, Matricula, Activo
    ("REP-01", "Marcos Ibáñez", "610 000 001", "rep01@example.com", "Moto", "0001-AAA", True),
    ("REP-02", "Lucía Cano", "610 000 002", "rep02@example.com", "Furgoneta", "0002-BBB", True),
    ("REP-03", "Pablo Serrano", "610 000 003", "rep03@example.com", "Moto", "0003-CCC", True),
    ("REP-04", "Irene Solís", "610 000 004", "rep04@example.com", "Moto", "0004-DDD", True),
    ("REP-05", "Hugo Barrios", "610 000 005", "rep05@example.com", "Furgoneta", "0005-EEE", True),
    ("REP-06", "Nuria Peña", "610 000 006", "rep06@example.com", "Moto", "0006-FFF", True),
    ("REP-07", "Raúl Ortiz", "610 000 007", "rep07@example.com", "Furgoneta", "0007-GGG", True),
    ("REP-08", "Elena Marín", "610 000 008", "rep08@example.com", "Moto", "0008-HHH", False),
]

_cob = [
    ("REP-01", "ZON-01"), ("REP-01", "ZON-02"),
    ("REP-02", "ZON-01"), ("REP-02", "ZON-03"), ("REP-02", "ZON-06"),
    ("REP-03", "ZON-03"),
    ("REP-04", "ZON-04"),
    ("REP-05", "ZON-02"), ("REP-05", "ZON-04"), ("REP-05", "ZON-06"),
    ("REP-06", "ZON-05"),
    ("REP-07", "ZON-05"), ("REP-07", "ZON-03"),
    ("REP-08", "ZON-03"),
]
coberturas = [(f"COB-{i:02d}", r, z) for i, (r, z) in enumerate(_cob, 1)]

# (EnvioID, Cliente, Zona, Repartidor, Tamano, Destino, Destinatario, TelDest, Fecha, Estado)
_env = [
    ("ENV-001", "CLI-01", "ZON-01", "REP-01", "Pequeño", "Calle de Fuencarral 70, Madrid", "Ana Torres", "620 000 001", date(2026, 12, 15), "Recogido"),
    ("ENV-002", "CLI-02", "ZON-03", "REP-03", "Mediano", "Paseo de las Delicias 25, Madrid", "Carlos Vega", "620 000 002", date(2026, 12, 15), "En reparto"),
    ("ENV-003", "CLI-07", "ZON-06", "REP-02", "Grande", "Calle de Albasanz 15, Madrid", "Almacén Beta SL", "620 000 003", date(2026, 12, 15), "En reparto"),
    ("ENV-004", "CLI-03", "ZON-04", "REP-04", "Pequeño", "Calle de O'Donnell 40, Madrid", "Sofía Ramos", "620 000 004", date(2026, 12, 15), "Recogido"),
    ("ENV-005", "CLI-05", "ZON-05", "REP-06", "Mediano", "Calle de la Princesa 31, Madrid", "Diego Molina", "620 000 005", date(2026, 12, 15), "Entregado"),
    ("ENV-006", "CLI-06", "ZON-02", "REP-05", "Grande", "Calle de Orense 18, Madrid", "Oficina Gamma SA", "620 000 006", date(2026, 12, 14), "Entregado"),
    ("ENV-007", "CLI-04", "ZON-01", "REP-01", "Pequeño", "Calle del Carmen 8, Madrid", "Marta Gil", "620 000 007", date(2026, 12, 14), "Incidencia"),
    ("ENV-008", "CLI-08", "ZON-03", "REP-07", "Grande", "Calle de Embajadores 99, Madrid", "Taller Delta SL", "620 000 008", date(2026, 12, 14), "Incidencia"),
    ("ENV-009", "CLI-01", "ZON-05", "REP-06", "Pequeño", "Calle de Serrano 61, Madrid", "Laura Prieto", "620 000 009", date(2026, 12, 14), "Entregado"),
    ("ENV-010", "CLI-02", "ZON-04", "REP-05", "Mediano", "Calle de Alcalá 300, Madrid", "Javier Rey", "620 000 010", date(2026, 12, 13), "Incidencia"),
    ("ENV-011", "CLI-07", "ZON-02", "REP-01", "Mediano", "Calle de Infanta Mercedes 22, Madrid", "Elisa Campos", "620 000 011", date(2026, 12, 15), "Recogido"),
    ("ENV-012", "CLI-03", "ZON-06", "REP-02", "Mediano", "Calle de Valportillo 6, Madrid", "Ferretería Épsilon", "620 000 012", date(2026, 12, 13), "Entregado"),
]
_cli = {c[0]: c for c in clientes}
_zon = {z[0]: z for z in zonas}
envios = []
for (eid, cid, zid, rid, tam, dest, nom, tel, fec, est) in _env:
    precio = round(_zon[zid][2] * MULT_TAMANO[tam], 2)
    envios.append((eid, cid, zid, rid, tam, _cli[cid][4], dest, nom, tel, fec, est, precio))

incidencias = [  # IncidenciaID, EnvioID, Tipo, Descripcion, Foto, FechaHora, Resuelta
    ("INC-001", "ENV-007", "Destinatario ausente", "Nadie abre la puerta tras dos intentos.", None, datetime(2026, 12, 14, 12, 40), False),
    ("INC-002", "ENV-008", "Dirección incorrecta", "El número indicado no existe en la calle.", None, datetime(2026, 12, 14, 17, 5), False),
    ("INC-003", "ENV-010", "Paquete dañado", "La caja llegó aplastada en la esquina.", None, datetime(2026, 12, 13, 10, 20), True),
    ("INC-004", "ENV-007", "Destinatario ausente", "Segundo intento sin respuesta; se deja aviso.", None, datetime(2026, 12, 15, 9, 55), False),
    ("INC-005", "ENV-010", "Entrega rechazada", "El destinatario no acepta el paquete dañado.", None, datetime(2026, 12, 13, 10, 35), True),
]

TABLAS = {
    "Clientes": (["ClienteID", "Nombre", "Telefono", "Email", "Direccion"], clientes),
    "Zonas": (["ZonaID", "Nombre", "TarifaBase", "Activa"], zonas),
    "Repartidores": (["RepartidorID", "Nombre", "Telefono", "Email", "Vehiculo", "Matricula", "Activo"], repartidores),
    "Coberturas": (["CoberturaID", "RepartidorID", "ZonaID"], coberturas),
    "Envios": (["EnvioID", "ClienteID", "ZonaID", "RepartidorID", "Tamano", "DireccionOrigen",
                "DireccionDestino", "Destinatario", "TelefonoDestinatario", "FechaEnvio", "Estado", "Precio"], envios),
    "Incidencias": (["IncidenciaID", "EnvioID", "Tipo", "Descripcion", "Foto", "FechaHora", "Resuelta"], incidencias),
}


def comprobar():
    """Integridad de claves, referencias y reglas de negocio sobre los datos."""
    errores = []
    claves = {}
    for nombre, (cols, filas) in TABLAS.items():
        ids = [f[0] for f in filas]
        if len(ids) != len(set(ids)):
            errores.append(f"{nombre}: claves duplicadas")
        if any(not i or i != i.strip() for i in ids):
            errores.append(f"{nombre}: clave vacia o con espacios")
        if any(len(f) != len(cols) for f in filas):
            errores.append(f"{nombre}: filas con distinto numero de columnas")
        claves[nombre] = set(ids)
        if not 3 <= len(filas) <= 15:
            errores.append(f"{nombre}: {len(filas)} registros (fuera de rango razonable)")

    rep = {r[0]: r for r in repartidores}
    cob = {(c[1], c[2]) for c in coberturas}
    for c in coberturas:
        if c[1] not in claves["Repartidores"] or c[2] not in claves["Zonas"]:
            errores.append(f"{c[0]}: referencia invalida")
    if len(cob) != len(coberturas):
        errores.append("Coberturas: pareja repartidor+zona repetida")
    for e in envios:
        eid, cid, zid, rid, tam, _o, _d, _n, _t, _f, est, precio = e
        if cid not in claves["Clientes"] or zid not in claves["Zonas"] or rid not in claves["Repartidores"]:
            errores.append(f"{eid}: referencia invalida")
        if (rid, zid) not in cob:
            errores.append(f"{eid}: el repartidor no cubre la zona")
        if tam == "Grande" and rep[rid][4] != "Furgoneta":
            errores.append(f"{eid}: paquete grande con moto")
        if est not in ("Recogido", "En reparto", "Entregado", "Incidencia"):
            errores.append(f"{eid}: estado invalido")
        if abs(precio - _zon[zid][2] * MULT_TAMANO[tam]) > 0.001:
            errores.append(f"{eid}: precio incoherente")
    con_inc = {i[1] for i in incidencias}
    for i in incidencias:
        if i[1] not in claves["Envios"]:
            errores.append(f"{i[0]}: EnvioID invalido")
    for e in envios:
        if (e[10] == "Incidencia") != (e[0] in con_inc):
            errores.append(f"{e[0]}: estado Incidencia y tabla Incidencias no coinciden")
    # cobertura de pruebas
    if {e[10] for e in envios} != {"Recogido", "En reparto", "Entregado", "Incidencia"}:
        errores.append("faltan estados representados")
    if {e[4] for e in envios} != set(MULT_TAMANO):
        errores.append("faltan tamanos representados")
    if {rep[e[3]][4] for e in envios} != {"Moto", "Furgoneta"}:
        errores.append("faltan tipos de vehiculo en envios")
    return errores


def escribir():
    wb = Workbook()
    wb.remove(wb.active)
    for nombre, (cols, filas) in TABLAS.items():
        ws = wb.create_sheet(nombre)
        ws.append(cols)
        for c in ws[1]:
            c.font = Font(bold=True)
        for f in filas:
            ws.append(list(f))
        for i, col in enumerate(cols, 1):
            letra = get_column_letter(i)
            ws.column_dimensions[letra].width = max(14, min(42, len(col) + 6))
            for celda in ws[letra][1:]:
                if isinstance(celda.value, datetime):
                    celda.number_format = "dd/mm/yyyy hh:mm"
                elif isinstance(celda.value, date):
                    celda.number_format = "dd/mm/yyyy"
                elif col in ("TarifaBase", "Precio"):
                    celda.number_format = "0.00"
        ws.freeze_panes = "A2"
    SALIDA.parent.mkdir(exist_ok=True)
    wb.save(SALIDA)


if __name__ == "__main__":
    errs = comprobar()
    if errs:
        print("ERRORES DE INTEGRIDAD:")
        print("\n".join(" - " + e for e in errs))
        sys.exit(1)
    escribir()
    print(f"OK: {SALIDA}")
    for n, (_c, f) in TABLAS.items():
        print(f"  {n}: {len(f)} registros")

