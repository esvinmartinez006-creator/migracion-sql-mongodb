import pandas as pd
import json

# Leer CSV con separador ;
clientes = pd.read_csv(
    "clientes.csv",
    sep=";",
    header=None,
    names=[
        "id_cliente",
        "nombre",
        "dpi",
        "direccion",
        "telefono",
        "correo",
        "estado"
    ]
)

cuentas = pd.read_csv(
    "cuentas.csv",
    sep=";",
    header=None,
    names=[
        "id_cuenta",
        "id_cliente",
        "id_tipo_cuenta",
        "saldo",
        "fecha_apertura"
    ]
)

prestamos = pd.read_csv(
    "prestamos.csv",
    sep=";",
    header=None,
    names=[
        "id_prestamo",
        "id_cliente",
        "id_tipo_prestamo",
        "monto",
        "interes",
        "plazo",
        "saldo"
    ]
)

pagos = pd.read_csv(
    "pagos.csv",
    sep=";",
    header=None,
    names=[
        "id_pago",
        "id_prestamo",
        "fecha_pago",
        "monto"
    ]
)

resultado = []

# Recorrer clientes
for _, cliente in clientes.iterrows():

    cliente_doc = {
        "id_cliente": int(cliente["id_cliente"]),
        "nombre": cliente["nombre"],
        "dpi": str(cliente["dpi"]),
        "direccion": cliente["direccion"],
        "telefono": str(cliente["telefono"]),
        "correo": cliente["correo"],
        "estado": cliente["estado"],
        "cuentas": [],
        "prestamos": []
    }

    # Buscar cuentas del cliente
    cuentas_cliente = cuentas[
        cuentas["id_cliente"] == cliente["id_cliente"]
    ]

    for _, cuenta in cuentas_cliente.iterrows():

        cuenta_doc = {
            "id_cuenta": int(cuenta["id_cuenta"]),
            "id_tipo_cuenta": int(cuenta["id_tipo_cuenta"]),
            "saldo": float(cuenta["saldo"]),
            "fecha_apertura": str(cuenta["fecha_apertura"])
        }

        cliente_doc["cuentas"].append(cuenta_doc)

    # Buscar préstamos del cliente
    prestamos_cliente = prestamos[
        prestamos["id_cliente"] == cliente["id_cliente"]
    ]

    for _, prestamo in prestamos_cliente.iterrows():

        prestamo_doc = {
            "id_prestamo": int(prestamo["id_prestamo"]),
            "id_tipo_prestamo": int(prestamo["id_tipo_prestamo"]),
            "monto": float(prestamo["monto"]),
            "interes": float(prestamo["interes"]),
            "plazo": int(prestamo["plazo"]),
            "saldo": float(prestamo["saldo"]),
            "pagos": []
        }

        # Buscar pagos del préstamo
        pagos_prestamo = pagos[
            pagos["id_prestamo"] == prestamo["id_prestamo"]
        ]

        for _, pago in pagos_prestamo.iterrows():

            pago_doc = {
                "id_pago": int(pago["id_pago"]),
                "fecha_pago": str(pago["fecha_pago"]),
                "monto": float(pago["monto"])
            }

            prestamo_doc["pagos"].append(pago_doc)

        cliente_doc["prestamos"].append(prestamo_doc)

    resultado.append(cliente_doc)

# Guardar JSON final
with open("clientes_final.json", "w", encoding="utf-8") as f:
    json.dump(resultado, f, indent=4, ensure_ascii=False)

print("Migración completada correctamente")
