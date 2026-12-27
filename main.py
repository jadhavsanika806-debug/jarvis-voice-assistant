import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
from openai import OpenAI

engine = pyttsx3.init()


def speak(text):
    engine.say(text)
    engine.runAndWait()


def aiProcess(command):
    client = OpenAI()  # reads OPENAI_API_KEY from the terminal
    response = client.chat.completions.create(
        model="gpt-5.6-terra",
        messages=[
            {"role": "system", "content": "You are Jarvis, a helpful assistant. Give short answers."},
            {"role": "user", "content": command}
        ]
    )
    return response.choices[0].message.content


def processCommand(c):
    c = c.lower()

    if "open google" in c:
        speak("Opening Google")
        webbrowser.open("https://google.com")

    elif "open youtube" in c:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "open facebook" in c:
        speak("Opening Facebook")
        webbrowser.open("https://facebook.com")

    elif "open linkedin" in c:
        speak("Opening LinkedIn")
        webbrowser.open("https://linkedin.com")

    elif c.startswith("play"):
        song = c.replace("play", "", 1).replace(" ", "")
        print("Looking for:", song)
        link = musiclibrary.music.get(song)
        if link:
            speak(f"Playing {song}")
            webbrowser.open(link)
        else:
            speak("Song not found. Please try again.")

    else:
        # Let OpenAI handle the request
        speak(aiProcess(c))


# ================= MAIN LOOP =================

if __name__ == "__main__":
    speak("Initializing Jarvis...")
    r = sr.Recognizer()

    while True:
        try:
            # Wake word
            with sr.Microphone() as source:
                r.adjust_for_ambient_noise(source, duration=1)
                print("Listening for wake word...")
                audio = r.listen(source, timeout=5, phrase_time_limit=2)

            word = r.recognize_google(audio, language="en-IN")
            print("Heard:", word)

            if "jarvis" in word.lower():
                speak("Yaa")

                # Listen for actual command
                with sr.Microphone() as source:
                    r.adjust_for_ambient_noise(source, duration=1)
                    print("Jarvis active, listening for command...")
                    audio = r.listen(source, timeout=5, phrase_time_limit=8)

                command = r.recognize_google(audio, language="en-IN")
                print("Command:", command)
                processCommand(command)

        except sr.WaitTimeoutError:
            pass  # nobody spoke
        except sr.UnknownValueError:
            print("Could not understand, try again")
        except Exception as e:
            print("Error:", e)