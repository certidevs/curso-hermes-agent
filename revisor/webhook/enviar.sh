# uso: sh enviar.sh <ruta> <fichero.json>
FIRMA=$(openssl dgst -sha256 -hmac s3creto-de-revision "$2" | awk '{print $NF}')
curl -s -w ' [%{http_code}]\n' -X POST "http://127.0.0.1:8644/webhooks/$1" \
  -H "X-GitHub-Event: pull_request" -H "X-Hub-Signature-256: sha256=$FIRMA" --data-binary "@$2"
