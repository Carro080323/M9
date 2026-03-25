import os
import time
import random
import msvcrt
from bcolors import bcolors

os.system('')
os.system('cls')

print(f"{bcolors.CYAN}Välkommen till Gissa Talet{bcolors.DEFAULT}")
print("Tryck på valfri tangent för att starta...")
msvcrt.getwch()

os.system('cls')

print(f"{bcolors.YELLOW}Förbereder slumpmässigt tal...{bcolors.DEFAULT}")
time.sleep(1.2)

secret_number = random.randint(1, 100)
attempts = 0
is_running = True

print(f"{bcolors.PURPLE}Gissa ett tal mellan 1 och 100.{bcolors.DEFAULT}")

while is_running:
    try:
        guess_input = input(f"\n{bcolors.BLUE}Din gissning: {bcolors.DEFAULT}")
        guess = int(guess_input)
        attempts += 1

        if guess == secret_number:
            os.system('cls')
            print(f"{bcolors.GREEN}{bcolors.BOLD}Snyggt! Du hittade rätt tal!{bcolors.DEFAULT}")
            print(f"Antal försök: {attempts}")
            is_running = False

        elif guess < secret_number:
            print(f"{bcolors.RED}Ledtråd: Högre!{bcolors.DEFAULT}")

        else:
            print(f"{bcolors.RED}Ledtråd: Lägre!{bcolors.DEFAULT}")

    except ValueError:
        print(f"{bcolors.YELLOW}Felaktig inmatning. Använd bara siffror.{bcolors.DEFAULT}")

print(f"\n{bcolors.CYAN}Tryck på en knapp för att avsluta programmet.{bcolors.DEFAULT}")
msvcrt.getwch()