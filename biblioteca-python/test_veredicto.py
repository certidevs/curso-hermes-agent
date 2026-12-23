import unittest

from veredicto import revisar


class AgenteDoble:
    """Contesta lo que le digas y apunta lo que le piden."""

    def __init__(self, *resultados):
        self.resultados = list(resultados)
        self.llamadas = []

    def run_conversation(self, **datos):
        self.llamadas.append(datos)
        return self.resultados.pop(0)


def bien(texto, mensajes=()):
    return {"completed": True, "final_response": texto, "messages": list(mensajes)}


class PruebasVeredicto(unittest.TestCase):
    def test_la_segunda_vuelta_lleva_el_historial(self):
        agente = AgenteDoble(bien("Resta euros", ["historial"]), bien('{"veredicto": "con fallos", "hallazgos": ["Resta euros"]}'))
        self.assertEqual(revisar(agente, "diff")["veredicto"], "con fallos")
        self.assertEqual(agente.llamadas[1]["conversation_history"], ["historial"])

    def test_un_error_con_texto_no_es_un_veredicto(self):
        fallo = {"completed": False, "error": "HTTP 503", "final_response": "El proveedor no responde", "messages": []}
        with self.assertRaisesRegex(RuntimeError, "503"):
            revisar(AgenteDoble(fallo), "diff")

    def test_rechaza_un_json_con_otra_forma(self):
        with self.assertRaises(ValueError):
            revisar(AgenteDoble(bien("mal"), bien('{"resultado": "mal"}')), "diff")


if __name__ == "__main__":
    unittest.main()
