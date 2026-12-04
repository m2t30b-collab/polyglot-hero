# 🎤 Polyglot Hero

Juego de pronunciación por voz hecho en Python. El juego te muestra una palabra en español y tú la dices en inglés. Reconoce tu voz, traduce la palabra y compara.

## Cómo se juega
1. Elige un nivel: `facil`, `medio` o `dificil`.
2. El juego elige una palabra al azar de ese nivel.
3. Di la palabra en inglés al micrófono.
4. Cada acierto suma 1 punto, y 3 aciertos seguidos dan un bonus de +2.
5. Tienes 3 vidas. Con el tercer error, termina el juego.

## Instalación
```
pip install -r requirements.txt
python main.py
```
Necesitas micrófono e internet (usa el reconocimiento de voz y el traductor de Google).

## Cómo funciona
`sounddevice` y `scipy` graban tu voz, `speech_recognition` la convierte en texto, `googletrans` traduce la palabra al inglés y se comparan ambos en minúsculas.

## Mejoras posibles
Más palabras por nivel, otros idiomas y un ranking de puntuaciones.
