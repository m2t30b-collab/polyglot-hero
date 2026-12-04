import asyncio
import random

import sounddevice as sd
import speech_recognition as sr
from googletrans import Translator
from scipy.io.wavfile import write

words_by_level = {
    "facil": ["gato", "perro", "manzana", "leche", "sol"],
    "medio": ["banano", "escuela", "amigo", "ventana", "amarillo"],
    "dificil": ["tecnologia", "universidad", "informacion", "pronunciacion", "imaginacion"]
}

SAMPLE_RATE = 44100
SECONDS = 4
FILENAME = "grabacion.wav"

recognizer = sr.Recognizer()
translator = Translator()


def translate_to_english(word):
    result = translator.translate(word, src="es", dest="en")
    if asyncio.iscoroutine(result):
        result = asyncio.run(result)
    return result.text.lower()


def choose_level():
    print("🎤 ¡BIENVENIDO A POLYGLOT HERO! 🎤")
    print("Te doy una palabra en español y tú la dices en inglés.")
    print("Tienes 3 vidas ❤️❤️❤️. ¡No las pierdas!\n")
    while True:
        level = input("Elige tu nivel 👉 facil / medio / dificil: ").strip().lower()
        if level in words_by_level:
            return level
        print("❌ Nivel no válido, intenta de nuevo.")


def record_and_recognize():
    print("🎙️ Habla ahora... (" + str(SECONDS) + " segundos)")
    audio = sd.rec(int(SECONDS * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=1, dtype="int16")
    sd.wait()
    write(FILENAME, SAMPLE_RATE, audio)

    with sr.AudioFile(FILENAME) as source:
        data = recognizer.record(source)
    try:
        return recognizer.recognize_google(data, language="en-US")
    except (sr.UnknownValueError, sr.RequestError):
        return ""


def play():
    level = choose_level()
    score = 0
    errors = 0
    streak = 0

    while errors < 3:
        word = random.choice(words_by_level[level])
        translated = translate_to_english(word)
        print("\n📖 Palabra en español: " + word)
        print("🗣️ Dila en inglés")

        recognized = record_and_recognize()
        recognized = recognized.lower()
        print("👂 Dijiste: " + recognized)

        if recognized == translated:
            streak += 1
            score += 1
            if streak == 3:
                score += 2
                streak = 0
                print("🔥 ¡Racha de 3! Bonus +2 puntos")
            print("✅ ¡Correcto! Puntos: " + str(score))
        else:
            errors += 1
            streak = 0
            print("❌ Incorrecto. Era: " + translated)
            print("Vidas: " + "❤️" * (3 - errors) + "🖤" * errors)

    print("\n💀 GAME OVER 💀")
    print("🏆 Puntuación final: " + str(score))
    if score >= 10:
        print("🌟 ¡Eres un maestro de los idiomas!")
    elif score >= 5:
        print("👍 ¡Muy bien, sigue practicando!")
    else:
        print("💪 ¡Inténtalo de nuevo, tú puedes!")


if __name__ == "__main__":
    play()
