#!/usr/bin/env python3
"""Impide que el agente publique con `git push`."""
import json
import sys

aviso = json.load(sys.stdin)
orden = aviso["tool_input"]["command"]
# Escribe aquí la comprobación.
