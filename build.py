"""Compila HOSTCELL.txt a HOSTCELL.8xp y revisa errores que la TI-84 Plus
(OS 2.55) solo mostraría al ejecutar el programa.
"""
import re
import sys
from pathlib import Path
from tivars import TIProgram

# Comandos sin argumentos que tivars convierte en letras si no llevan espacio.
SIN_ARGUMENTOS = ("Pause", "SetUpEditor", "FnOff", "PlotsOff", "AxesOn")


def revisar(nombre, source):
    errores = []
    for n, linea in enumerate(source.splitlines(), 1):
        fuera = re.sub(r'"[^"]*"?', "", linea)
        if '""' in linea:
            errores.append((n, 'texto vacío "": concatenarlo da ERR:INVALID DIM'))
        nivel = 0
        for c in fuera:
            nivel += (c == "{") - (c == "}")
            if nivel > 1:
                errores.append((n, "lista dentro de una lista: ERR:SYNTAX"))
                break
    for n, motivo in errores:
        print(f"{nombre}.txt:{n}: {motivo}", file=sys.stderr)
    return not errores


ok = True
for nombre in sys.argv[1:] or ["HOSTCELL"]:
    source = Path(nombre + ".txt").read_text().strip()
    source = re.sub(rf"^({'|'.join(SIN_ARGUMENTOS)})$", r"\1 ", source, flags=re.M)
    if not revisar(nombre, source):
        ok = False
        continue
    program = TIProgram(name=nombre)
    program.load_string(source)
    assert program.string() == source.replace("pi", "π"), nombre
    data = program.data
    # Ningún comando debe quedar convertido en letras minúsculas sueltas.
    assert not any(data[i] == 0xBB and 0xB0 <= data[i + 1] <= 0xCA for i in range(len(data) - 1)), nombre
    # Un token de modelos a color sube la versión y la TI-84 Plus rechaza el envío (USB 0x31).
    assert program.get_min_os().model not in ("TI-84+CSE", "TI-84+CE", "TI-83PCE"), program.get_min_os()
    program.save(nombre + ".8xp")
    print(nombre, len(data), "bytes")
sys.exit(not ok)
