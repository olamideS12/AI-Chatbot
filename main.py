import re, random
from colorama import Fore, init

init(autoreset=True)

destination = {
    "cities" :["New York", "paris", "Tokyo", "Sydney", "Rio de Janeiro", "Cape Town", "Moscow", "Dubai", "Singapore", "Los Angeles"],
    "mountains" :["Mount Everest", "K2", "Kangchenjunga", "Lhotse", "Makalu", "Cho Oyu"]
}

def recommend():
    preference = input("Choose cities or mountains:")
    if preference in destination:
        place = random .choice(destination[preference])
        print(f"How about {place}?")

        answer = input("Yes/No?: ")

        if answer == "yes":
            print(f"Great! Enjoy your trip to {place}!")
        else:
            print("Okay, let's try again.")
            recommend()
    else:
        print("Unkown location")
        recommend()

def chat():
    while True:
        print("\n Choose: Recommend or exit")
        user_input = input("Choose one:")
        if "recommend" in user_input:
            recommend()

        elif "exit" in user_input:
         print("Goodbye!")
         break

   
chat()
