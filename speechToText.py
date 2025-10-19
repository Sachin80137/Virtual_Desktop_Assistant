import speech_recognition as sr

def speechToText():

    r= sr.Recognizer()
    with sr.Microphone() as source:
        audio = r.listen(source)
    try:
        voice_date=""
        voice_date = r.recognize_google(audio)
        print(voice_date)
        return voice_date
    except sr.UnknownValueError:
        print("error")
    except sr.RequestError:
        print("RequestError")


speechToText()
