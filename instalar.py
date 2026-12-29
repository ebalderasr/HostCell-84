"""Deja la TI-84 Plus lista: apps de TI, programas de HostCell-84 y reloj.

Uso (desde el proyecto, con la calculadora en la pantalla principal):
  ./instalar           instala lo marcado "incluir" en apps.json que falte, los programas y el reloj
  ./instalar --todo    también las apps opcionales (CellSheet)
  ./instalar --bajar   solo descarga las apps a apps/, sin tocar la calculadora

Las apps se bajan de education.ti.com a apps/ (fuera de Git: su licencia no permite
redistribuirlas) y se comprueba su SHA-256. Las que ya están instaladas no se reenvían.
Los programas siempre se reenvían, para dejar la versión del repositorio; las listas
con datos no se tocan.
"""
import hashlib
import json
import re
import sys
import urllib.request
from pathlib import Path

from ti import Calc

BASE = Path(__file__).resolve().parent
APPS = BASE / "apps"


def bajar(app):
    ruta = APPS / app["archivo"]
    if not ruta.exists():
        print("Descargando", app["nombre"], "de", app["url"])
        APPS.mkdir(exist_ok=True)
        with urllib.request.urlopen(app["url"], timeout=120) as r:
            datos = r.read()
        ruta.write_bytes(datos)
    if hashlib.sha256(ruta.read_bytes()).hexdigest() != app["sha256"]:
        ruta.unlink()
        raise SystemExit(f"{ruta.name}: el archivo no coincide con apps.json (SHA-256). Se borró.")
    return ruta


def con(orden, *args):
    """Cada orden en su propia conexión: tras leer versión o lista, isready ya no contesta."""
    calc = Calc()
    try:
        return getattr(calc, orden)(*args)
    finally:
        calc.close()


def memoria(info):
    def kb(etiqueta):
        m = re.search(etiqueta + r": (\d+) B", info)
        return int(m.group(1)) if m else 0
    return kb("Free RAM"), kb("Free Flash")


def main(args):
    manifiesto = json.loads((BASE / "apps.json").read_text())
    apps = [a for a in manifiesto["apps"] if a["incluir"] or "--todo" in args]
    rutas = {a["nombre"]: bajar(a) for a in apps}
    if "--bajar" in args:
        return

    info = con("info")
    ram, flash = memoria(info)
    print(re.search(r"Product Name: .*", info).group(0), "|", re.search(r"OS Version: .*", info).group(0))
    _, instaladas = con("listar")
    faltan = [a for a in apps if a["nombre"] not in instaladas]
    # Cada app ocupa páginas de 16 KB en la flash; el .8xk es Intel HEX, más del doble que el binario.
    paginas = sum(-(-rutas[a["nombre"]].stat().st_size // 2 // 16384) for a in faltan)
    if paginas * 16384 > flash:
        raise SystemExit(f"No cabe: hacen falta {paginas * 16} KB de flash y hay {flash // 1024} KB")
    for a in faltan:
        print("Instalando", a["nombre"], "(unos 10 s)…")
        con("send", str(rutas[a["nombre"]]))
    for p in manifiesto["programas"]:
        print("Enviando", p)
        con("send", str(BASE / p))
    print("Reloj:", con("reloj").strftime("%Y-%m-%d %H:%M"), "(24 h, día/mes/año)")
    variables, instaladas = con("listar")
    ram, flash = memoria(con("info"))
    print("Apps:", " ".join(instaladas))
    print("Programas y variables:", " ".join(variables))
    print(f"Libre: RAM {ram // 1024} KB, flash {flash // 1024} KB")

if __name__ == "__main__":
    if "-h" in sys.argv or "--help" in sys.argv:
        raise SystemExit(__doc__)
    main(sys.argv[1:])
