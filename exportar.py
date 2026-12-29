"""Exporta los datos de HOSTCELL desde una TI-84 Plus USB a archivos CSV nuevos.

Uso: ./exportar NOMBRE   crea, solo si tienen datos:
  NOMBRE_hoja.csv            hoja de cultivo y columnas calculadas
  NOMBRE_conteos.csv         conteos guardados (con pase si se calculó)
  NOMBRE_alimentaciones.csv  alimentaciones guardadas
  NOMBRE_cineticas.csv       cinéticas de dos puntos guardadas
"""
import csv
import ctypes as ct
import sys
import tempfile
import zipfile
from decimal import Decimal
from pathlib import Path
from tivars import TIRealList

CLONAS = {1: "WT", 2: "A", 3: "B", 4: "C", 5: "D", 6: "E", 7: "X"}
HOJA = ["CLONA", "T", "XV", "GLC", "LAC", "GLN", "GLU", "PROT",
        "MU", "IVCD", "QGLC", "QLAC", "QGLN", "QGLU", "QP"]
REGISTROS = {
    "HCN": ("conteos", ["fecha", "hora", "vivas", "muertas", "cuadros", "dilucion",
                        "Xv_1e6_mL", "Xmuertas_1e6_mL", "viabilidad_pct",
                        "V_pase_mL", "C2_1e6_mL", "inoculo_mL"]),
    "HAL": ("alimentaciones", ["fecha", "hora", "Xv_1e6_mL", "glucosa_g_L", "glutamina_mM",
                               "meta_glc_g_L", "meta_gln_mM", "stock_glc_g_L", "stock_gln_mM",
                               "vol_cultivo_mL", "alimento_glc_mL", "alimento_gln_mL"]),
    "HKI": ("cineticas", ["fecha", "hora", "dt_h", "mu_1_h", "IVCD_1e6_cel_h_mL",
                          "qGlc", "qLac", "qGln", "qGlu", "q_especifica"]),
}


def leer(destino):
    lib = ct.CDLL("libticalcs2.so.13")
    for name in ("ticables", "tifiles", "ticalcs"):
        getattr(lib, name + "_library_init")()
    lib.ticables_handle_new.restype = lib.ticalcs_handle_new.restype = ct.c_void_p
    cable = ct.c_void_p(lib.ticables_handle_new(5, 1))  # USB, puerto 1
    calc = ct.c_void_p(lib.ticalcs_handle_new(13))  # TI84P_USB
    if not cable or not calc or lib.ticalcs_cable_attach(calc, cable):
        raise RuntimeError("Comprueba la conexión USB de la TI-84 Plus")
    try:
        if lib.ticalcs_calc_isready(calc):
            raise RuntimeError("Sal del programa y vuelve a intentar")
        # TIG_RAM excluye aplicaciones y archivos archivados.
        if lib.ticalcs_calc_recv_tigroup2(calc, bytes(destino), 1):
            raise RuntimeError("No se pudo leer la RAM")
    finally:
        lib.ticalcs_cable_detach(calc)


def texto(d, faltante, cifras=None):
    """Decimal sin ceros sobrantes; el valor faltante queda vacío."""
    if d in faltante:
        return ""
    if cifras:
        d = Decimal(f"{d:.{cifras}g}")
    return f"{d.normalize():f}"


def listas(tig, tmp):
    datos = {}
    with zipfile.ZipFile(tig) as z:
        for nombre in z.namelist():
            clave = nombre.rsplit(".", 1)[0].upper()
            if nombre.lower().endswith(".8xl"):
                ruta = Path(tmp) / (clave + ".8xl")
                ruta.write_bytes(z.read(nombre))
                datos[clave] = [v.decimal() for v in TIRealList.open(str(ruta)).list()]
    return datos


def escribir(ruta, encabezado, filas):
    if not filas:
        return
    with ruta.open("x", newline="", encoding="utf8") as f:
        w = csv.writer(f)
        w.writerow(encabezado)
        w.writerows(filas)
    print(len(filas), "filas en", ruta)


def main(base):
    with tempfile.TemporaryDirectory() as tmp:
        tig = Path(tmp) / "ram.tig"
        leer(tig)
        datos = listas(tig, tmp)
    columnas = [datos.get(n, []) for n in HOJA]
    n = len(columnas[1])
    if n and all(len(c) == n for c in columnas[:8]):
        filas = []
        for i in range(n):
            clona = columnas[0][i]
            fila = [CLONAS.get(int(clona), texto(clona, ()))]
            fila += [texto(c[i], (-1,)) for c in columnas[1:8]]
            # Calculadas: 0 = sin intervalo previo o dato faltante (la IVCD sí vale 0).
            fila += [texto(c[i], () if k == 1 else (0,), 6) if i < len(c) else ""
                     for k, c in enumerate(columnas[8:])]
            filas.append(fila)
        escribir(Path(f"{base}_hoja.csv"),
                 ["clona", "tiempo", "Xv_1e6_mL", "glucosa_g_L", "lactato_g_L", "glutamina_mM",
                  "glutamato_mM", "proteina_mg_L", "mu_1_por_unidad_t", "IVCD_acumulada",
                  "qGlc_pmol_cel_d", "qLac_pmol_cel_d", "qGln_pmol_cel_d", "qGlu_pmol_cel_d",
                  "qP_pg_cel_d"], filas)
    elif n:
        print("La hoja tiene columnas de distinto largo: revisa STAT 1")
    for clave, (sufijo, encabezado) in REGISTROS.items():
        v = datos.get(clave, [])
        k = len(encabezado)
        filas = []
        for i in range(0, len(v) - k + 1, k):
            fila = [texto(x, (-1, 10 ** 99), 8) for x in v[i:i + k]]
            f, h = int(v[i]), int(v[i + 1])
            fila[0] = f"{f // 10000:04d}-{f // 100 % 100:02d}-{f % 100:02d}"
            fila[1] = f"{h // 100:02d}:{h % 100:02d}"
            if clave == "HKI":
                fila[-1] = "si" if v[i + k - 1] else "no"
            filas.append(fila)
        escribir(Path(f"{base}_{sufijo}.csv"), encabezado, filas)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
