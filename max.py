import time

import os

os.system("")  

YELLOW = "\033[93m"
CYAN = "\033[96m"
MAGENTA = "\033[95m"
GREEN = "\033[92m"
RED = "\033[91m"
RESET = "\033[0m"  

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def typewriter(text, delay=0.04, color=""):
    print(color, end="")
    for letter in text:
        print(letter, end="", flush=True)
        time.sleep(delay)
    print(RESET)

frames = [
    ["", "", "        .", "", ""],
    ["", "        |", "      --*--", "        |", ""],
    ["        |", "        |", "   -----*-----", "        |", "        |"],
    ["    \\   |   /", "     \\  |  /", "  ----- * -----", "     /  |  \\", "    /   |   \\"],
]

for frame in frames:
    clear()
    print(YELLOW + "\n".join(frame) + RESET)
    time.sleep(0.7)

time.sleep(0.5)
print()
typewriter("MISSION PASSED! +Respect", delay=0.06, color=GREEN)
time.sleep(0.5)

print()
print(MAGENTA + "=" * 40 + RESET)
typewriter("   HAPPY MEN'S DAY, MAX!", delay=0.08, color=MAGENTA)
print(MAGENTA + "=" * 40 + RESET)
print()

wishes = [
    ("For being a safe space...well...apart from the ragebait", MAGENTA),
    ("Wishing Ferarri more luck, just 10 times less than Verstappen's", RED),
    ("May every mission pass first try, zero wanted stars", GREEN),
    ("May every manga chapter drop on time, no hiatus", CYAN),
    ("Wishing you smooth deploys, fast queries, and very few bugs....great menta health more money", YELLOW),
]

for text, color in wishes:
    typewriter("  > " + text, color=color)
    time.sleep(0.6)

print()
typewriter("Level up complete. Enjoy your day, Max!", color=CYAN)
