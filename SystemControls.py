# ***************** This module will control your System controls *****************

import os
from src import TTS

# shutdown the System
def shutdown_system():
    TTS.speak("Good Bye...")
    os.system("shutdown /s /t 5")


# Restart the System
def restart_system():
    TTS.speak("I think you are having trouble in something, I am restarting the System")
    TTS.speak("By the way, still i am not so intelligent that i could start Automatically, So plz dont forget to start me")
    os.system("shutdown /r /t 5")
