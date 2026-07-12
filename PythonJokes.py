# ************** This module is used for speaking jokes **************

import pyjokes
from src import TTS

# Make a joke
def jokes():
    joke = pyjokes.get_joke()
    TTS.speak(joke)
