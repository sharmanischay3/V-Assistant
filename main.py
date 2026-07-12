import sys
from src import *

sys.path.append(r'D:\PyCharm\Projects\Maria\MyContacts')

if __name__ == "__main__":
    from src.modules.greetMe import greet_me
    greet_me()

    while True:
        query = listen()

        if "open" in query:
            from src.modules.AppOpenClose import open_apps
            open_apps(query)

        elif "close" in query:
            from src.modules.AppOpenClose import closing_apps
            closing_apps(query)

        elif "google" in query:
            from src.modules.SearchOnline import search_google
            search_google(query)

        elif "youtube" in query:
            from src.modules.SearchOnline import search_youtube
            search_youtube(query)

        elif "wikipedia" in query:
            from src.modules.SearchOnline import search_wikipedia
            search_wikipedia(query)

        elif "search" in query:
            from src.modules.SearchOnline import search_about
            search_about(query)

        elif "temperature" in query:
            from src.modules.aboutNow import temperature_now
            temperature_now(query)

        elif "time" in query:
            from src.modules.aboutNow import speak_current_time
            speak_current_time(query)

        elif "send" in query and "message" in query:
            from MyContacts import sendMessage_whatsapp

        elif "ip address" in query:
            from src.modules.SearchOnline import get_ip_address
            get_ip_address()

        elif "laugh" in query or "joke" in query:
            from src.modules.PythonJokes import jokes
            jokes()

        elif "shutdown the system" in query:
            from src.modules.SystemControls import shutdown_system
            shutdown_system()

        elif "restart the system" in query:
            from src.modules.SystemControls import restart_system
            restart_system()

        elif "bye" in query:
            sys.exit()
