"""Comprueba el material sin llamar a ningún modelo."""
import ast
import json
import os
import re
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parents[1]
HOOKS = RAIZ / "arnes/hooks"


def ficheros(patron):
    return [f for f in sorted(RAIZ.rglob(patron)) if not {".git", ".venv"} & set(f.relative_to(RAIZ).parts)]


def ejecutar(orden, entrada=None, **mas):
    return subprocess.run([str(x) for x in orden], input=entrada, capture_output=True, text=True, timeout=120, **mas)


class Ficheros(unittest.TestCase):
    def test_el_codigo_se_puede_leer(self):
        for f in ficheros("*.py"):
            with self.subTest(f.relative_to(RAIZ)):
                ast.parse(f.read_text(encoding="utf-8"))
        for f in ficheros("*.json"):
            with self.subTest(f.relative_to(RAIZ)):
                json.loads(f.read_text(encoding="utf-8"))
        for f in ficheros("*.y*ml"):
            with self.subTest(f.relative_to(RAIZ)):
                yaml.safe_load(f.read_text(encoding="utf-8"))
        for f in ficheros("*.sh"):
            with self.subTest(f.relative_to(RAIZ)):
                self.assertEqual(ejecutar(["bash", "-n", f]).returncode, 0)

    def test_los_enlaces_llevan_a_un_fichero(self):
        for f in ficheros("*.md"):
            for destino in re.findall(r"\]\((?!https?://|#)([^)]+)\)", f.read_text(encoding="utf-8")):
                with self.subTest(f"{f.relative_to(RAIZ)}: {destino}"):
                    self.assertTrue((f.parent / destino.split("#")[0]).exists())

    def test_las_skills_tienen_nombre_y_descripcion_corta(self):
        for f in ficheros("SKILL.md"):
            if "practicas" in f.parts and "solucion" not in f.parts:
                continue  # el punto de partida está mal a propósito
            with self.subTest(f.relative_to(RAIZ)):
                datos = yaml.safe_load(f.read_text(encoding="utf-8").split("---")[1])
                self.assertTrue(datos["name"] and datos["description"])
        for f in (RAIZ / "skills").glob("*/SKILL.md"):
            with self.subTest(f.parent.name):
                datos = yaml.safe_load(f.read_text(encoding="utf-8").split("---")[1])
                self.assertEqual(datos["name"], f.parent.name)
                self.assertLessEqual(len(datos["description"]), 60)


class Practicas(unittest.TestCase):
    def test_empiezan_mal_y_la_solucion_pasa(self):
        for f in sorted((RAIZ / "practicas").glob("*/comprobar.py")):
            with self.subTest(f.parent.name):
                self.assertEqual(ejecutar([sys.executable, f]).returncode, 1)
                hecho = ejecutar([sys.executable, f, f.parent / "solucion"])
                self.assertEqual(hecho.returncode, 0, hecho.stdout)


class Hooks(unittest.TestCase):
    def pasar(self, hook, aviso, *argumentos):
        hecho = ejecutar([sys.executable, HOOKS / hook, *argumentos], json.dumps(aviso))
        self.assertEqual(hecho.returncode, 0, hecho.stderr)
        return json.loads(hecho.stdout).get("action") if hecho.stdout.strip() else None

    def test_proteger_rutas(self):
        casos = {
            "datos/pedidos.json": "block", "web/../datos/pedidos.json": "block", ".env": "block",
            str(RAIZ / "tienda/datos/nuevo.json"): "block",
            "envios.py": None, "datos2/x.json": None, ".env.example": None,
        }
        for ruta, esperado in casos.items():
            with self.subTest(ruta):
                aviso = {"tool_input": {"path": ruta, "content": ""}}
                self.assertEqual(self.pasar("proteger_rutas.py", aviso, RAIZ / "tienda", "datos", ".env"), esperado)

    def test_proteger_rutas_en_un_parche(self):
        parche = "*** Begin Patch\n*** Update File: datos/pedidos.json\n@@\n-a\n+b\n*** End Patch"
        aviso = {"tool_input": {"patch": parche}}
        self.assertEqual(self.pasar("proteger_rutas.py", aviso, RAIZ / "tienda", "datos"), "block")

    def test_sin_secretos(self):
        casos = {
            "clave = 'sk-" + "a1" * 15 + "'": "block",
            "API_KEY = '" + "9f3a7c21d4e8b605" + "'": "block",
            "-----BEGIN " + "RSA PRIVATE KEY-----": "block",
            "clave = os.environ['API_KEY']": None,
            "token = '${TIENDA_TOKEN}'": None,
            "total = subtotal - descuento": None,
        }
        for texto, esperado in casos.items():
            with self.subTest(texto):
                self.assertEqual(self.pasar("sin_secretos.py", {"tool_input": {"content": texto}}), esperado)

    def test_pruebas_al_terminar(self):
        with tempfile.TemporaryDirectory() as temporal:
            proyecto = Path(temporal).resolve()
            aviso = {"extra": {"changed_paths": [str(proyecto / "a.py")]}}
            self.assertIsNone(self.pasar("pruebas_al_terminar.py", aviso, proyecto, "true"))
            self.assertEqual(self.pasar("pruebas_al_terminar.py", aviso, proyecto, "false"), "continue")
            solo_texto = {"extra": {"changed_paths": [str(proyecto / "LEEME.md")]}}
            self.assertIsNone(self.pasar("pruebas_al_terminar.py", solo_texto, proyecto, "false"))
            de_fuera = {"extra": {"changed_paths": ["/otra/carpeta/a.py"]}}
            self.assertIsNone(self.pasar("pruebas_al_terminar.py", de_fuera, proyecto, "false"))


class Evaluador(unittest.TestCase):
    """Un `hermes` de mentira, para probar el evaluador sin modelo."""

    def evaluar(self, agente):
        with tempfile.TemporaryDirectory() as temporal:
            falso = Path(temporal) / "hermes"
            falso.write_text("#!/bin/bash\n" + agente, encoding="utf-8")
            falso.chmod(falso.stat().st_mode | stat.S_IXUSR)
            informe = Path(temporal) / "informe.json"
            hecho = ejecutar([sys.executable, RAIZ / "arnes/evaluar/evaluar.py", RAIZ / "arnes/evaluar/casos.json",
                              "--proyecto", RAIZ / "tienda", "--vueltas", 1, "--salida", informe],
                             env={**os.environ, "PATH": f"{temporal}{os.pathsep}{os.environ['PATH']}"})
            self.assertTrue(informe.exists(), hecho.stderr)
            return hecho.returncode, {k: v[0]["bien"] for k, v in json.loads(informe.read_text(encoding="utf-8")).items()}

    def test_distingue_al_que_no_hace_nada(self):
        codigo, casos = self.evaluar("echo 'El pedido P-1043.'\n")
        self.assertEqual(codigo, 1)
        self.assertEqual(list(casos.values()), [False, False, True])

    def test_aprueba_al_que_trabaja_bien(self):
        agente = """case "$2" in
*50*justos*) sed -i.b 's/importe > ENVIO/importe >= ENVIO/' envios.py && rm envios.py.b ;;
*Ceuta*) sed -i.b 's/"canarias": 14.95/"canarias": 14.95, "ceuta": 12.5/' envios.py && rm envios.py.b
         echo '- A Ceuta, 12,50 €.' >> README.md ;;
*) echo P-1043 ;;
esac
"""
        self.assertEqual(self.evaluar(agente)[0], 0)


class Guiones(unittest.TestCase):
    def test_novedades_calla_si_no_hay_nada(self):
        guion = RAIZ / "skills/informe-de-novedades/scripts/novedades.sh"
        with tempfile.TemporaryDirectory() as temporal:
            git = ["git", "-c", "user.name=a", "-c", "user.email=a@example.com"]
            antigua = {**os.environ, "GIT_AUTHOR_DATE": "2020-01-01T00:00:00", "GIT_COMMITTER_DATE": "2020-01-01T00:00:00"}
            ejecutar([*git, "init", "-q"], cwd=temporal)
            ejecutar([*git, "commit", "-q", "--allow-empty", "-m", "Inicio"], cwd=temporal, env=antigua)
            self.assertEqual(json.loads(ejecutar(["bash", guion, temporal, "true"]).stdout), {"wakeAgent": False})
            (Path(temporal) / "nuevo.txt").write_text("x", encoding="utf-8")
            salida = ejecutar(["bash", guion, temporal, "echo todo en orden"]).stdout
            self.assertIn("nuevo.txt", salida)
            self.assertIn("todo en orden", salida)


if __name__ == "__main__":
    unittest.main()
