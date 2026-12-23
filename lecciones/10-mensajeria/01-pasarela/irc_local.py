"""Un servidor IRC de juguete para probar la pasarela sin salir de tu equipo.

python3 irc_local.py servidor                     deja el servidor escuchando
python3 irc_local.py ana "¿Qué hace envios.py?"   escribe al bot como ana y enseña lo que contesta
python3 irc_local.py eva "¿Me ayudas?" 30         lo mismo, pero espera como mucho 30 segundos
"""
import socket
import socketserver
import sys
import time

PUERTO = 6677
clientes = {}


class Cliente(socketserver.StreamRequestHandler):
    def enviar(self, linea):
        self.wfile.write(f"{linea}\r\n".encode())

    def handle(self):
        nick = ""
        for bruto in self.rfile:
            orden, _, resto = bruto.decode(errors="replace").rstrip("\r\n").partition(" ")
            if orden == "NICK":
                nick = resto
                clientes[nick] = self
            elif orden == "USER":
                self.enviar(f":local 001 {nick} :Hola")
            elif orden == "PING":
                self.enviar(f"PONG {resto}")
            elif orden == "PRIVMSG":
                destino, _, texto = resto.partition(" :")
                if destino in clientes:
                    clientes[destino].enviar(f":{nick}!{nick}@local PRIVMSG {destino} :{texto}")
                else:
                    print(f"[{destino}] <{nick}> {texto}", flush=True)
        if clientes.get(nick) is self:
            del clientes[nick]


def servidor():
    socketserver.ThreadingTCPServer.allow_reuse_address = True
    socketserver.ThreadingTCPServer.daemon_threads = True
    with socketserver.ThreadingTCPServer(("127.0.0.1", PUERTO), Cliente) as s:
        print(f"Servidor IRC en 127.0.0.1:{PUERTO}", flush=True)
        s.serve_forever()


def escribir(nick, texto, espera=240, silencio=12):
    with socket.create_connection(("127.0.0.1", PUERTO)) as s:
        s.sendall(f"NICK {nick}\r\nUSER {nick} 0 * :{nick}\r\n".encode())
        time.sleep(0.5)
        s.sendall(f"PRIVMSG hermes-bot :{texto}\r\n".encode())
        print(f"<{nick}> {texto}", flush=True)
        s.settimeout(1)
        limite, ultimo, pendiente = time.time() + espera, None, b""
        while time.time() < limite and not (ultimo and time.time() - ultimo > silencio):
            try:
                trozo = s.recv(4096)
            except TimeoutError:
                continue
            if not trozo:
                break
            *lineas, pendiente = (pendiente + trozo).split(b"\r\n")
            for linea in lineas:
                cabeza, _, mensaje = linea.decode(errors="replace").partition(" :")
                if "PRIVMSG" in cabeza:
                    print(f"<hermes-bot> {mensaje}", flush=True)
                    ultimo = time.time()
        if not ultimo:
            print(f"(sin respuesta en {espera} segundos)")


if __name__ == "__main__":
    if sys.argv[1:] == ["servidor"]:
        servidor()
    else:
        escribir(sys.argv[1], sys.argv[2], *map(int, sys.argv[3:]))
