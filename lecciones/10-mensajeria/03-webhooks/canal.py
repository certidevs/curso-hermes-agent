"""Un canal IRC de juguete: imprime los mensajes que recibe."""
import socketserver


class Canal(socketserver.StreamRequestHandler):
    def handle(self):
        nick = ""
        for linea in self.rfile:
            orden, _, resto = linea.decode(errors="replace").rstrip("\r\n").partition(" ")
            if orden == "NICK":
                nick = resto
            elif orden == "USER":
                self.wfile.write(f":local 001 {nick} :Hola\r\n".encode())
            elif orden == "PING":
                self.wfile.write(f"PONG {resto}\r\n".encode())
            elif orden == "PRIVMSG":
                destino, _, texto = resto.partition(" :")
                print(f"[{destino}] {texto}", flush=True)


socketserver.ThreadingTCPServer.allow_reuse_address = True
socketserver.ThreadingTCPServer.daemon_threads = True
socketserver.ThreadingTCPServer(("127.0.0.1", 6678), Canal).serve_forever()
