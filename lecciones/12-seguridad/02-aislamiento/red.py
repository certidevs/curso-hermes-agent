import os
import urllib.request

print("proxy:", os.environ.get("HTTPS_PROXY"))
print("clave:", os.environ.get("OPENAI_API_KEY"))
for url in ("https://example.com/", "https://pypi.org/simple/"):
    try:
        urllib.request.urlopen(url, timeout=10)
        print(url, "respuesta recibida")
    except Exception as error:
        print(url, "->", error)
