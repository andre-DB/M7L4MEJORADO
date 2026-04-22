import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
import random

# CONFIG
duration = 4
sample_rate = 44100
recognizer = sr.Recognizer()

# DICCIONARIOS
facil = {
    "casa": "house",
    "perro": "dog",
    "gato": "cat",
    "agua": "water",
    "sol": "sun"
}

medio = {
    "rápido": "fast",
    "comida": "food",
    "escuela": "school",
    "ventana": "window",
    "cansado": "tired"
}

dificil = {
    "desarrollo": "development",
    "responsabilidad": "responsibility",
    "oportunidad": "opportunity",
    "conocimiento": "knowledge",
    "internacional": "international"
}

# MENU
print("Bienvenido a HABLA CORRECTO")
print("Practica tu ingles con voz\n")

print("Elige dificultad:")
print("1 Facil")
print("2 Medio")
print("3 Dificil")

op = input("Opcion: ")

if op == "1":
    palabras = facil
    nivel = "Facil"
elif op == "2":
    palabras = medio
    nivel = "Medio"
else:
    palabras = dificil
    nivel = "Dificil"

print(f"\nNivel: {nivel}")

puntos = 0
vidas = 3
rondas = 3

# JUEGO
for i in range(rondas):

    if vidas == 0:
        print("\nGAME OVER")
        break

    palabra = random.choice(list(palabras.keys()))
    traduccion = palabras[palabra]

    print(f"\nPalabra: {palabra}")
    print(f"Vidas: {vidas}")

    input("Presiona ENTER y habla...")

    print("Grabando...")
    recording = sd.rec(int(duration * sample_rate),
                       samplerate=sample_rate,
                       channels=1,
                       dtype="int16")
    sd.wait()

    wav.write("voz.wav", sample_rate, recording)

    with sr.AudioFile("voz.wav") as source:
        audio = recognizer.record(source)

    try:
        dicho = recognizer.recognize_google(audio, language="en-US").lower()
        print("Dijiste:", dicho)

        if traduccion in dicho:
            print("Correcto")
            puntos += 10
        else:
            print(f"Incorrecto, era: {traduccion}")
            vidas -= 1

    except:
        print("No se entendio tu voz")
        vidas -= 1

# FINAL
print("\nFIN DEL JUEGO")
print(f"Puntos: {puntos}")
print(f"Vidas restantes: {vidas}")

if vidas == 0:
    print("Te quedaste sin vidas")
elif puntos == 30:
    print("Pro nivel dios")
elif puntos >= 20:
    print("Vas bien")
else:
    print("Practica mas")

print("Gracias por jugar")