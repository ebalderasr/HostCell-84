"""Deja la TI-84 Plus lista: apps de TI, programas de HostCell-84 y reloj.

Uso (desde el proyecto, con la calculadora en la pantalla principal):
  ./instalar           instala lo marcado "incluir" en apps.json que falte, los programas y el reloj
  ./instalar --todo    también las apps opcionales (CellSheet)
  ./instalar --bajar   solo descarga las apps a apps/, sin tocar la calculadora

Las apps se bajan de education.ti.com y ticalc.org a apps/ (fuera de Git: no son
nuestras para redistribuirlas) y se comprueba su SHA-256. Las que ya están instaladas no se reenvían.
Los programas siempre se reenvían, para dejar la versión del repositorio; las listas
con datos no se tocan. Si zStart está instalado, los programas van archivados (flash).
"""
import hashlib
import json
import re
import sys
import tempfile
import urllib.request
import zipfile
from pathlib import Path

from tivars import TIProgram

from ti import Calc

BASE = Path(__file__).resolve().parent
APPS = BASE / "apps"


def descargar(url, ruta, sha256):
    if not ruta.exists():
        print("Descargando", url)
        APPS.mkdir(exist_ok=True)
        with urllib.request.urlopen(url, timeout=120) as r:
            ruta.write_bytes(r.read())
    if hashlib.sha256(ruta.read_bytes()).hexdigest() != sha256:
        ruta.unlink()
        raise SystemExit(f"{ruta.name}: el archivo no coincide con apps.json (SHA-256). Se borró.")


def bajar(app):
    """Deja el .8xk en apps/. Algunas apps vienen dentro de un zip ("miembro")."""
    ruta = APPS / app["archivo"]
    if "miembro" not in app:
        descargar(app["url"], ruta, app["sha256"])
        return ruta
    if not ruta.exists():
        zipruta = APPS / app["url"].rsplit("/", 1)[1]
        descargar(app["url"], zipruta, app["sha256_zip"])
        with zipfile.ZipFile(zipruta) as z:
            ruta.write_bytes(z.read(app["miembro"]))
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
    # Con zStart ("Run from home") los programas corren archivados: viven en la flash,
    # sobreviven a un borrado de RAM y dejan la RAM para los datos.
    archivar = "zStart" in instaladas + [a["nombre"] for a in faltan]
    with tempfile.TemporaryDirectory() as tmp:
        for p in manifiesto["programas"]:
            ruta = BASE / p
            if archivar:
                prog = TIProgram.open(str(ruta))
                prog.archived = True
                ruta = Path(tmp) / p
                prog.save(str(ruta))
            print("Enviando", p, "(archivado)" if archivar else "")
            con("send", str(ruta))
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
