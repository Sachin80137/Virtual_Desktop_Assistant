import TextToSpeech
import speechToText
import datetime
import webbrowser
import weather


def Action(data):
    user_date = data.lower()

    if "what is you name" in user_date:
        TextToSpeech.TextToSpeech("My name is virtual assistant")
        return "My name is virtual assistant"

    elif "hello" in user_date or "hye" in user_date:
        TextToSpeech.TextToSpeech("hey, sir how i can help you")
        return 'hey, sir how i can help you'


    elif "good morning" in user_date:
        TextToSpeech.TextToSpeech("good morning sir")
        return 'good morning sir'


    elif "time now" in user_date:
        current_time = datetime.now()
        Time = (str)(current_time) + "Hour:", (str)(current_time.minute) + "Minute"
        TextToSpeech.TextToSpeech(Time)
        return Time

    elif "shutdown" in user_date:
        TextToSpeech.TextToSpeech("ok sir")
        return 'ok sir'

    elif "play music" in user_date:
        webbrowser.open("https://gaana.com is now ready for you")
        TextToSpeech.TextToSpeech("gaana.com is now ready for you")
        return "gaana.com is now ready for you"

    elif "youtube" in user_date:
        webbrowser.open("https://youtube.com is now ready for you")
        TextToSpeech.TextToSpeech("youtube.com is now ready for you")
        return "youtube.com is now ready for you"

    elif "open google" in user_date:
        webbrowser.open("https://google.com is now ready for you")
        TextToSpeech.TextToSpeech("google.com is now ready for you")
        return "google.com is now ready for you"

    elif "weather" in user_date :
        ans = weather.weather()
        TextToSpeech.TextToSpeech(ans)
        return ans


    else:
        TextToSpeech.TextToSpeech("I'm not able to understand")
        return "I'm not able to understand"