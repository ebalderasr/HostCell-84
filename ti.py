"""Control de la TI-84 Plus por USB para pruebas: envío, teclas y capturas.

Uso (desde el proyecto, con ./ti):
  ./ti send HOSTCELL.8xp       envía un programa o lista a la RAM
  ./ti send apps/scitools.8xk  instala una app en la flash
  ./ti list                    lista variables y apps instaladas
  ./ti info                    modelo, sistema y memoria libre
  ./ti del NOMBRE [tipo]       borra un programa (tipo 5, por omisión) o una app (36)
  ./ti reloj                   pone la fecha y hora de la computadora
  ./ti keys PRGM 1 ENTER ...   pulsa teclas en orden
  ./ti screen salida.png       guarda la pantalla 96x64 escalada x4
Teclas: 0-9 . , - ENTER CLEAR DEL MEM QUIT PRGM APPS MODE MATH Y= WINDOW ZOOM TRACE GRAPH UP DOWN LEFT RIGHT y STO.
El signo - es la tecla (-) de número negativo.
"""
import ctypes as ct
import datetime
import struct
import sys
import time
import zlib

KEYS = {"RIGHT": 0x01, "LEFT": 0x02, "UP": 0x03, "DOWN": 0x04, "ENTER": 0x05,
        "CLEAR": 0x09, "DEL": 0x0A, "MEM": 0x36, "PRGM": 0x2D, "APPS": 0x2C, "MODE": 0x45, "MATH": 0x32, "Y=": 0x49, "WINDOW": 0x48, "ZOOM": 0x2E, "TRACE": 0x5A, "GRAPH": 0x44, "QUIT": 0x40, "STO": 0x8A, ",": 0x8B,
        "-": 0x8C, ".": 0x8D}
KEYS.update({str(d): 0x8E + d for d in range(10)})


class GNode(ct.Structure):
    pass


GNode._fields_ = [("data", ct.c_void_p), ("next", ct.POINTER(GNode)), ("prev", ct.POINTER(GNode)),
                  ("parent", ct.POINTER(GNode)), ("children", ct.POINTER(GNode))]


class Clock(ct.Structure):
    _fields_ = [("year", ct.c_uint16), ("month", ct.c_uint8), ("day", ct.c_uint8), ("hours", ct.c_uint8),
                ("minutes", ct.c_uint8), ("seconds", ct.c_uint8), ("time_format", ct.c_uint8),
                ("date_format", ct.c_uint8), ("state", ct.c_int)]


def nombres(arbol):
    """Nombres de un árbol de libticalcs: raíz → carpetas → VarEntry (nombre en el byte 1024)."""
    out = []
    carpeta = ct.cast(arbol, ct.POINTER(GNode)).contents.children if arbol else None
    while carpeta:
        e = carpeta.contents.children
        while e:
            out.append(ct.string_at(e.contents.data + 1024, 32).split(b"\0")[0].decode(errors="replace"))
            e = e.contents.next
        carpeta = carpeta.contents.next
    return out


class Calc:
    def __init__(self):
        lib = self.lib = ct.CDLL("libticalcs2.so.13")
        for name in ("ticables", "tifiles", "ticalcs"):
            getattr(lib, name + "_library_init")()
        lib.ticables_handle_new.restype = ct.c_void_p
        lib.ticalcs_handle_new.restype = ct.c_void_p
        self.cable = ct.c_void_p(lib.ticables_handle_new(5, 1))  # USB, puerto 1
        self.calc = ct.c_void_p(lib.ticalcs_handle_new(13))  # TI84P_USB
        # 10 s en décimas: al instalar apps la calculadora borra sectores de flash y tarda
        # más que los 1.5 s por omisión; sin esto el envío se corta y queda una app a medias.
        if self.cable:
            lib.ticables_options_set_timeout(self.cable, 100)
        if not self.cable or not self.calc or lib.ticalcs_cable_attach(self.calc, self.cable):
            raise RuntimeError("Comprueba la conexión USB de la TI-84 Plus")
        # Saludo inicial: tras reconectar o encender, sin él fallan teclas y capturas.
        # Falla si hay un programa en curso; entonces no importa.
        lib.ticalcs_calc_isready(self.calc)

    def close(self):
        self.lib.ticalcs_cable_detach(self.calc)

    def ready(self):
        # isready negocia el tamaño de paquete DUSB; sin él, enviar desborda un búfer.
        if self.lib.ticalcs_calc_isready(self.calc):
            raise RuntimeError("La calculadora no responde: sal del programa en curso")

    def send(self, path):
        self.ready()
        if path.lower().endswith(".8xk"):
            if self.lib.ticalcs_calc_send_app2(self.calc, path.encode()):
                raise RuntimeError("No se pudo instalar " + path)
        elif self.lib.ticalcs_calc_send_var2(self.calc, 0, path.encode()):
            raise RuntimeError("No se pudo enviar " + path)

    def listar(self):
        """(variables, apps). Debe ir sola o tras órdenes sin error: si no, la calculadora no contesta."""
        self.ready()
        v, a = ct.c_void_p(), ct.c_void_p()
        if self.lib.ticalcs_calc_get_dirlist(self.calc, ct.byref(v), ct.byref(a)):
            raise RuntimeError("No se pudo listar la memoria")
        try:
            return nombres(v), nombres(a)
        finally:
            self.lib.ticalcs_dirlist_destroy(ct.byref(v))
            self.lib.ticalcs_dirlist_destroy(ct.byref(a))

    def borrar(self, nombre, tipo=0x05):
        """Borra una variable o app. VarEntry: carpeta[1024], nombre[1024], tipo en el byte 2048."""
        self.ready()
        ve = ct.create_string_buffer(4096)
        ve[1024:1024 + len(nombre)] = nombre.encode()
        ve[2048] = tipo
        if self.lib.ticalcs_calc_del_var(self.calc, ve):
            raise RuntimeError("No se pudo borrar " + nombre)

    def info(self):
        """Texto de libticalcs con modelo, sistema, pila y memoria libre."""
        self.ready()
        infos = ct.create_string_buffer(65536)  # CalcInfos, de sobra
        if self.lib.ticalcs_calc_get_version(self.calc, infos):
            raise RuntimeError("No se pudo leer la versión")
        texto = ct.create_string_buffer(8192)
        self.lib.ticalcs_infos_to_string(infos, texto, len(texto))
        return texto.value.decode(errors="replace")

    def reloj(self, ahora=None):
        """Pone fecha y hora (24 h, día/mes/año). libticalcs las escribe con una hora de desfase
        (mktime y horario de verano), así que se lee lo escrito y se compensa la diferencia."""
        self.ready()
        t = (ahora or datetime.datetime.now()).replace(microsecond=0)
        objetivo = t
        for _ in range(2):
            c = Clock(t.year, t.month, t.day, t.hour, t.minute, t.second, 24, 2, 1)
            if self.lib.ticalcs_calc_set_clock(self.calc, ct.byref(c)):
                raise RuntimeError("No se pudo poner el reloj")
            leido = Clock()
            if self.lib.ticalcs_calc_get_clock(self.calc, ct.byref(leido)):
                raise RuntimeError("No se pudo leer el reloj")
            puesto = datetime.datetime(leido.year, leido.month, leido.day, leido.hours, leido.minutes, leido.seconds)
            desfase = round((puesto - objetivo).total_seconds() / 60) * 60  # minutos enteros
            if not desfase:
                return puesto
            t -= datetime.timedelta(seconds=desfase)
        raise RuntimeError(f"El reloj quedó en {puesto}")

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
        elif args[0] == "list":
            variables, apps = calc.listar()
            print("Variables:", " ".join(variables) or "-")
            print("Apps:", " ".join(apps) or "-")
        elif args[0] == "del":
            calc.borrar(args[1], int(args[2]) if len(args) > 2 else 0x05)
        elif args[0] == "info":
            print(calc.info())
        elif args[0] == "reloj":
            print("Reloj:", calc.reloj().strftime("%Y-%m-%d %H:%M:%S"))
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
