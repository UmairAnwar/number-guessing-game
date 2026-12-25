import random
from colorama import Fore, Style, init

# Initialize Colorama for colored terminal output
init(autoreset=True)

# Generate a random number between 1 and 100
n = random.randint(1, 100)

a = -1
guesses = 1

# Display game title with ASCII graphics
print(Fore.CYAN + Style.BRIGHT + """
╔══════════════════════════════════════════╗
║                                          ║
║       🎮  NUMBER GUESSING GAME  🎮       ║
║                                          ║
║          Guess a Number (1-100)          ║
║                                          ║
╚══════════════════════════════════════════╝
""")

print(Fore.YELLOW + "   Let's see how smart you are!")
print(Fore.WHITE + "   Try to guess the hidden number.\n")

# Original game logic
while(a != n):
    guesses += 1

    a = int(input(Fore.GREEN + "\n  ➤ Guess a Number: "))

    if(a > n):
        print(Fore.RED + "  ↓ Lower Number Please!")
    elif(a < n):
        print(Fore.YELLOW + "  ↑ Higher Number Please!")

# Display winning message
print(Fore.GREEN + Style.BRIGHT + """
╔══════════════════════════════════════════╗
║                                          ║
║          🏆  CONGRATULATIONS! 🏆         ║
║                                          ║
║             YOU WON THE GAME!            ║
║                                          ║
╚══════════════════════════════════════════╝
""")

print(Fore.CYAN + f"   🎯 Correct Number: {n}")
print(Fore.YELLOW + f"   ⭐ Total Attempts: {guesses}")

print(Fore.MAGENTA + "\n   Thanks for playing! 🎮\n")
