import random
import winsound
import time
import os

health = 100


# ========== ATMOSPHERE FUNCTIONS ==========

def slow_print(text):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(0.03)
    print()


def show_house():
    print("""
                       🕯️  🕯️
                 ====================
                 |   ⚰️    ⚰️     |
                 |                👁️ |
                 |      ________      |
                 |     |        |     |
                 |     |  HAUNT  |     |
                 |_____|________|_____|
                    /   /        \   \\
                   /___/          \___\\
    """)
    time.sleep(1)


def lightning():
    os.system("cls")
    print("⚡ LIGHTNING STRIKES ⚡")
    winsound.Beep(1200, 200)
    time.sleep(0.3)
    os.system("cls")
    show_house()


def jumpscare_art():
    print("""
        ██▓███   ▒█████   ▒█████   ███▄ ▄███▓
       ▓██░  ██▒▒██▒  ██▒▒██▒  ██▒▓██▒▀█▀ ██▒
       ▓██░ ██▓▒▒██░  ██▒▒██░  ██▒▓██    ▓██░
       ▒██▄█▓▒ ▒▒██   ██░▒██   ██░▒██    ▒██ 
       ▒██▒ ░  ░░ ████▓▒░░ ████▓▒░▒██▒   ░██▒
       ▒▓▒░ ░  ░░ ▒░▒░▒░ ░ ▒░▒░▒░ ░ ▒░   ░  ░
    """)
    winsound.Beep(1000, 300)
    winsound.Beep(700, 300)


# ========== GAME LOGIC ==========

def jumpscare():
    global health
    chance = random.randint(1, 4)
    if chance == 1:
        jumpscare_art()
        damage = random.randint(15, 35)
        health -= damage
        slow_print(f"\nSomething attacks you! You lose {damage} health.")
        slow_print(f"❤️ Health: {health}")
        if health <= 0:
            slow_print("💀 You have died...")
            return True
    return False


# ========== GAME START ==========

os.system("cls")
show_house()

name = input("Enter your name: ")
slow_print(f"\nWelcome {name}... to the haunted house.")
slow_print(f"❤️ Starting Health: {health}")
time.sleep(2)
lightning()

answer = input("\nYou stand before the house. Enter through the door or go around back? (door/back): ").lower()

if jumpscare():
    exit()

if answer == "door":
    slow_print("\nThe door creaks open...")
    play = input("You see stairs and a basement door. (stairs/basement): ")

    if jumpscare():
        exit()

    if play == "stairs":
        health -= 30
        winsound.Beep(300, 400)
        slow_print("\nA ghost shoves you down the stairs!")
        slow_print(f"❤️ Health: {health}")

    elif play == "basement":
        health -= 40
        winsound.Beep(200, 500)
        slow_print("\nSomething claws your back in the darkness!")
        slow_print(f"❤️ Health: {health}")

    else:
        slow_print("The house doesn't understand your choice...")

elif answer == "back":
    slow_print("\nYou walk into the darkness behind the house...")
    play = input("You see a broken window and cellar door. (window/cellar): ")

    if jumpscare():
        exit()

    if play == "cellar":
        health -= 50
        winsound.Beep(150, 500)
        slow_print("\nThe floor collapses beneath you!")
        slow_print(f"❤️ Health: {health}")

    elif play == "window":
        play2 = input("Inside you hear footsteps. Hide or run? (hide/run): ")

        if jumpscare():
            exit()

        if play2 == "hide":
            survive = random.choice([True, False])
            if survive:
                slow_print("\nYou stay silent... the footsteps fade away.")
                slow_print("✨ YOU SURVIVED THE NIGHT ✨")
                exit()
            else:
                health -= 60
                jumpscare_art()
                slow_print(f"❤️ Health: {health}")

        elif play2 == "run":
            health -= 35
            winsound.Beep(200, 400)
            slow_print("\nYou trip over something!")
            slow_print(f"❤️ Health: {health}")

        else:
            slow_print("Fear freezes you...")

else:
    slow_print("The house watches you hesitate...")


# ========== END CHECK ==========

if health <= 0:
    slow_print("\n💀 Game Over 💀")
else:
    slow_print(f"\nYou escape with {health} health remaining...")
    slow_print("But something followed you home...")