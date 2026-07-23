import pyttsx3
import time

engine = pyttsx3.init()

engine.setProperty("rate", 170)
engine.setProperty("volume", 1.0)

print("Speaking 1...")
engine.say("Hello Muhammad Raffay")
engine.runAndWait()

time.sleep(2)

print("Speaking 2...")
engine.say("Welcome to Jarvis version two")
engine.runAndWait()

time.sleep(2)

print("Speaking 3...")
engine.say("Goodbye. Have a nice day.")
engine.runAndWait()

print("Finished")