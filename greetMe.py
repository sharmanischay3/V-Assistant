# *********************  greeting in starting  ************************

from src import TTS
from datetime import datetime


# greet me function
def greet_me():
    hour = int(datetime.now().hour)

    if 0 <= hour <= 12:
        greet = "Good Morning"
    elif 12 < hour < 18:
        greet = "Good Afternoon"
    else:
        greet = "Good Evening"

    TTS.speak(f"{greet}! Hey,How can i help you?")

