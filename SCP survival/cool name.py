import time
from player import *
from colorama import Fore


def slow(text, delay=0.02):
    for c in text:
        print(c, end="", flush=True)
        time.sleep(delay)
    print()


def show_status():
    print(Fore.CYAN + "\n===== STATUS =====")
    print("HP:", player["hp"], "/", player["max_hp"])
    print("Ammo:", player["ammo"])
    print("Weapon:", player["weapon"])
    print("Keycard Level:", player["keycard"])
    print("Panic:", game_state["panic_level"])
    print("Blink Meter:", game_state["blink_cooldown"])
    print("Inventory:", player["inventory"])
    print("==================\n" + Style.RESET_ALL)


def inventory_menu():
    while True:
        show_status()
        print("""
    Inventory Menu:
    1) Use item
    2) Reload weapon
    3) Drop item
    4) Exit
    """)
        c = input("> ")
        if c == "1":
            print("What item do you want to use? ")
            c = input("> ")
            if c in player["inventory"]:
                pass
            else:
                print("You don't have that!")
                return
        elif c == "2":
            player["ammo"] = player.get("max_ammo", 6)
            slow("Weapon reloaded.")
        elif c == "3":
            print("What item do you want to drop? ")
            c = input("> ")
            if c in player["inventory"]:
                player["inventory"].remove(c)
                slow(f"You dropped {c}")
            else:
                slow("Inventory empty.")
        elif c == "4":
            return


print("""
                 █▀▀▀█  █▀▀█  █▀▀█   █▀▀▀  █▀▀▀█  █  █  █▄  █  █▀▀▄  █▀▀█ ▀▀█▀▀ ▀█▀  █▀▀▀█  █▄  █ 
                 ▀▀▀▄▄  █     █▄▄█   █▀▀▀  █   █  █  █  █ █ █  █  █  █▄▄█   █    █   █   █  █ █ █ 
                 █▄▄▄█  █▄▄█  █      █     █▄▄▄█  █▄▄█  █  ▀█  █▄▄▀  █  █   █   ▄█▄  █▄▄▄█  █  ▀█
                                    SECURE   ●   CONTAIN   ●   PROTECT""")


def setup():
    slow("""
Enter story here
        """)
    print("""
    1) 
    2) 
    3) 
        """)
    c = input("> ")
    if c == "1":
        pass
    elif c == "2":
        pass
    elif c == "3":
        pass
    elif c == "inven":
        inventory_menu()
    else:
        print("""You have already been there.""")
        setup()
