"""Control de la TI-84 Plus por USB para pruebas: envío, teclas y capturas.

Uso (desde el proyecto, con ./ti):
  ./ti send HCBIO.8xp          envía un archivo a la RAM
  ./ti keys PRGM 1 ENTER ...   pulsa teclas en orden
  ./ti screen salida.png       guarda la pantalla 96x64 escalada x4
Teclas: 0-9 . , - ENTER CLEAR DEL MEM QUIT PRGM UP DOWN LEFT RIGHT y STO.
El signo - es la tecla (-) de número negativo.
"""
import ctypes as ct
import struct
import sys
import time
import zlib

KEYS = {"RIGHT": 0x01, "LEFT": 0x02, "UP": 0x03, "DOWN": 0x04, "ENTER": 0x05,
        "CLEAR": 0x09, "DEL": 0x0A, "MEM": 0x36, "PRGM": 0x2D, "QUIT": 0x40, "STO": 0x8A, ",": 0x8B,
        "-": 0x8C, ".": 0x8D}
KEYS.update({str(d): 0x8E + d for d in range(10)})


class Calc:
    def __init__(self):
        lib = self.lib = ct.CDLL("libticalcs2.so.13")
        for name in ("ticables", "tifiles", "ticalcs"):
            getattr(lib, name + "_library_init")()
        lib.ticables_handle_new.restype = ct.c_void_p
        lib.ticalcs_handle_new.restype = ct.c_void_p
        self.cable = ct.c_void_p(lib.ticables_handle_new(5, 1))  # USB, puerto 1
        self.calc = ct.c_void_p(lib.ticalcs_handle_new(13))  # TI84P_USB
        if not self.cable or not self.calc or lib.ticalcs_cable_attach(self.calc, self.cable):
            raise RuntimeError("Comprueba la conexión USB de la TI-84 Plus")
        # Saludo inicial: tras reconectar o encender, sin él fallan teclas y capturas.
        # Falla si hay un programa en curso; entonces no importa.
        lib.ticalcs_calc_isready(self.calc)

    def close(self):
        self.lib.ticalcs_cable_detach(self.calc)

    def send(self, path):
        # isready negocia el tamaño de paquete DUSB; sin él, enviar desborda un búfer.
        if self.lib.ticalcs_calc_isready(self.calc):
            raise RuntimeError("La calculadora no responde: sal del programa en curso")
        if self.lib.ticalcs_calc_send_var2(self.calc, 0, path.encode()):
            raise RuntimeError("No se pudo enviar " + path)

    def key(self, name):
        # Si la tecla inicia un programa, la calculadora no confirma: no es un error.
        if self.lib.ticalcs_calc_send_key(self.calc, KEYS[name.upper()]):
            print("Sin confirmación de la tecla", name, file=sys.stderr)
        time.sleep(0.25)

    def screen(self, path, scale=4):
        coord = (ct.c_int * 6)(0, 0, 0, 0, 0, 0)  # SCREEN_FULL
        bitmap = ct.POINTER(ct.c_uint8)()
        if self.lib.ticalcs_calc_recv_screen_rgb888(self.calc, coord, ct.byref(bitmap)):
            raise RuntimeError("No se pudo capturar la pantalla")
        w, h = coord[1], coord[2]
        rgb = bytes(bitmap[:w * h * 3])
        self.lib.ticalcs_free_screen(bitmap)
        rows = b""
        for y in range(h):
            line = b"".join(rgb[3 * (y * w + x):3 * (y * w + x) + 3] * scale for x in range(w))
            rows += (b"\0" + line) * scale
        chunk = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
        with open(path, "wb") as f:
            f.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w * scale, h * scale, 8, 2, 0, 0, 0))
                    + chunk(b"IDAT", zlib.compress(rows, 9)) + chunk(b"IEND", b""))


def main(args):
    calc = Calc()
    try:
        if args[0] == "send":
            for p in args[1:]:
                calc.send(p)
        elif args[0] == "keys":
            for k in args[1:]:
                calc.key(k)
        elif args[0] == "screen":
            calc.screen(args[1] if len(args) > 1 else "pantalla.png")
        else:
            raise SystemExit(__doc__)
    finally:
        calc.close()


if __name__ == "__main__":
    main(sys.argv[1:] or ["help"])
