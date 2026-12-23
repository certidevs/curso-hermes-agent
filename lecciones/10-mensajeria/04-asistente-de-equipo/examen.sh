# Hace al agente soporte cada pregunta de preguntas.txt, cada una en una sesión nueva.
: > respuestas.md
n=0
while IFS= read -r pregunta; do
  n=$((n + 1))
  printf '\n## %s. %s\n\n' "$n" "$pregunta" >> respuestas.md
  hermes -p soporte -z "$pregunta" < /dev/null >> respuestas.md
  echo "Pregunta $n contestada"
done < preguntas.txt
