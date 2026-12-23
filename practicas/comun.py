"""Lo que comparten los `comprobar.py`: cada comprobación dice qué falta y no solo que falla."""
import sys
from pathlib import Path


def carpeta(aqui):
    """La carpeta que se corrige: la de la práctica o la que se pasa por argumento."""
    return Path(sys.argv[1] if len(sys.argv) > 1 else aqui).resolve()


def corregir(comprobaciones):
    fallos = 0
    for texto, comprobacion in comprobaciones:
        try:
            motivo = comprobacion()
        except Exception as error:
            motivo = f"{type(error).__name__}: {error}"
        fallos += bool(motivo)
        print(f"FALTA  {texto}. {motivo}" if motivo else f"bien   {texto}")
    print("\nTodo bien" if not fallos else f"\nQuedan {fallos}")
    sys.exit(bool(fallos))
