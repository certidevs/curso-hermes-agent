"""Servidor IRC mínimo, solo para este equipo: reparte los mensajes privados."""
import socketserver

CONECTADOS = {}


class Cliente(socketserver.StreamRequestHandler):
    def enviar(self, linea):
        self.wfile.write(f"{linea}\r\n".encode())

    def handle(self):
        nick = None
        for bruta in self.rfile:
            orden, _, resto = bruta.decode(errors="ignore").rstrip("\r\n").partition(" ")
            if orden == "NICK":
                nick = resto
                CONECTADOS[nick] = self
                self.enviar(f":local 001 {nick} :Bienvenido")
            elif orden == "PING":
                self.enviar(f"PONG {resto}")
            elif orden == "JOIN":
                self.enviar(f":{nick} JOIN {resto}")
            elif orden == "PRIVMSG":
                destino, _, texto = resto.partition(" :")
                if destino in CONECTADOS:
                    CONECTADOS[destino].enviar(f":{nick} PRIVMSG {destino} :{texto}")


socketserver.ThreadingTCPServer.allow_reuse_address = True
socketserver.ThreadingTCPServer(("127.0.0.1", 6667), Cliente).serve_forever()
