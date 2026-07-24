from player import *
from combat import combat
import endings
import time
import random
from colorama import Fore, Style
from SCP_079_AI import SCP_079_AI, neutralize_079, sector_1_682, sector_2_682, sector_3_682
from terminal import terminal

# These are the things that can impact the story line.
game_state = {
    "helped class-d": False,
    "helped researcher": False,
    "helped sd guard": False,
    "foundation_trust": -1,
    "ci_trust": 0,
    "079_active": False,
    "079_neutralized": False,
    "682_escaped": False,
    "035_possession": 0,
    "008_infection": 0,
    "ready": False,
    "Time_Elapsed": 0,
    "nuke_active": False,
    "route": 0,
    "fire_extinguisher": False
}

# Keep track of rooms that has been visited.
Visited_Rooms = []

# For a cool effect
slow_print_delay = 0


def slow(text):
    for c in text:
        print(c, end="", flush=True)
        time.sleep(slow_print_delay)
    print()


# Fight with either 008 Zombies or 049 Zombies
def fight_with_zombie():
    print("\n🧟 SCP-008 INFECTED GRABS YOU!")
    print("MASH ENTER TO PUSH IT BACK!")
    print("DON'T LET IT BITE YOU!\n")
    input("Press Enter to Start")

    required_push = 0
    if not game_state["ready"]:
        required_push = 35
    if game_state["ready"]:
        required_push = 30
    push_power = 0

    time_limit = 10
    start_time = time.time()

    while True:

        elapsed = time.time() - start_time
        remaining = round(time_limit - elapsed, 1)

        if remaining <= 0:
            print("\n☠ The infected sinks its teeth into you!")
            c = ""
            while c != "EXIT":
                c = input("Type EXIT to leave.")
            player["hp"] = 0
            return False

        print(f"\nTime Left: {remaining}s")
        print(f"Resistance: {push_power}/{required_push}")

        input(">>> ")

        push_power += 1

        if not game_state["ready"]:
            if push_power % 6 == 0:
                print("Your arms are weakening...")
                time.sleep(0.3)

        if game_state["ready"]:
            if push_power % 5 == 0:
                print("Your arms are weakening...")
                time.sleep(0.3)

        if push_power >= required_push:
            print("\n💥 You shove the infected away!")
            print("It stumbles back into the hallway!")
            c = ""
            while c != "EXIT":
                c = input("Type EXIT to leave.")
            return True


# This game is time based so the more rooms you go to, the more dangerous it becomes.
def evaluating_time():
    game_state["Time_Elapsed"] += 1
    if game_state["008_infection"] != 0:
        game_state["008_infection"] += 1
    if game_state["008_infection"] >= 6:
        endings.infected_with_008()
    if game_state["035_possession"] != 0:
        game_state["035_possession"] += 1
    if game_state["035_possession"] >= 8:
        endings.possessed_035()
    if game_state["Time_Elapsed"] >= 15:
        game_state["079_active"] = True
    if game_state["079_neutralized"]:
        game_state["079_active"] = False
    if game_state["079_active"]:
        action = SCP_079_AI(game_state["Time_Elapsed"] - 14)
        if action == "682":
            game_state["682_escaped"] = True
            if game_state["route"] == 1:
                pass
            elif game_state["route"] == 2:
                pass
            elif game_state["route"] == 3:
                pass


def add_health(amount):
    if player["hp"] + amount > 100:
        player["hp"] = 100
    else:
        player["hp"] += amount


def pick_up(item):
    if len(player["inventory"]) < MAX_INV:
        player["inventory"].append(item)
        print(f"You picked up a {item}!")
    else:
        print("You have too many items!")
        print("Do you want to replace an item?")
        print(player["inventory"])
        print("""
1) Yes
2) No
        """)
        c = input("> ")
        if c == "1":
            print("What item? (Enter a number for the slot)")
            c = int(input("> "))
            player["inventory"][c - 1] = item
        else:
            return


def pick_up_weapon(weapon):
    if len(player["weapon"]) < MAX_WEP:
        player["weapon"].append(weapon)
        print(f"You picked up a {weapon}!")
    else:
        print("You have too many weapons!")
        print("Do you want to replace an weapon?")
        print(player["weapon"])
        print("""
1) Yes
2) No
                """)
        c = input("> ")
        if c == "1":
            print("What weapon? (Enter a number for the slot)")
            c = int(input("> "))
            player["weapon"][c - 1] = weapon
        else:
            return


def use_item(item):
    if item == "medkit":
        add_health(35)
        player["inventory"].remove("medkit")
    elif item == "bandage":
        add_health(15)
        player["inventory"].remove("bandage")
    elif item == "ammo":
        player["ammo"] += 6
        player["inventory"].remove("ammo")
    elif item == "scp-500":
        add_health(100)
        game_state["008_infection"] = 0
        player["inventory"].remove("scp-500")
    elif item == "food":
        player["inventory"].remove("food")
        add_health(10)
    elif item == "water":
        player["inventory"].remove("water")
        add_health(5)
    elif item == "scp-035":
        player["inventory"].remove("scp-035")
        endings.possessed_035()


def show_status():
    print(Fore.CYAN + "\n===== STATUS =====")
    print("HP:", player["hp"], "/", player["max_hp"])
    print("Ammo:", player["ammo"])
    print("Weapon:", player["weapon"])
    print("Keycard Level:", player["keycard"])
    print("Inventory:", player["inventory"])
    print("==================\n" + Style.RESET_ALL)


def inventory_menu():
    while True:
        show_status()
        print("""
Inventory Menu:
1) Use item
2) Drop item
3) Exit
""")
        c = input("> ")
        if c == "1":
            print("What item do you want to use? (Type a number for the slot.)")
            c = input("> ")
            try:
                use_item(player["inventory"][int(c)-1])
            except IndexError:
                print("That isn't a valid choice!")
        elif c == "2":
            print("""
What do you want to drop? 
1) Weapon
2) Item
            """)
            c = input("> ")
            if c == "2":
                print("What item do you want to drop? (type the name of the object)")
                c = input("> ")
                if c in player["inventory"]:
                    player["inventory"].remove(c)
                    slow(f"You dropped {c}")
                else:
                    slow("Inventory empty.")
            elif c == "1":
                print("What item do you want to drop? (type the name of the gun)")
                c = input("> ")
                if c in player["weapon"]:
                    player["weapon"].remove(c)
                    slow(f"You dropped {c}")
                else:
                    slow("Inventory empty.")
            else:
                print("Not an option.")
                return
        elif c == "3":
            return


def intro():
    print("""
Type inven for inventory!
Type a number for a choice!
    """)
    global slow_print_delay
    print("""
Do you want slow print?
1) Yes
2) No
    """)
    c = input("> ")
    if c == "1":
        slow_print_delay = 0.02
    else:
        pass
    slow("""
You are a Class-D in the SCP Foundation...


It was just a normal day in the SCP Foundation.
You were being taken to be a test subject for a variety of SCPs.
But before you reach the containment cell.
Siren blare across the facility and the alarms shine red.
The guards stop looking relaxed and raise their guns towards the shooting noise.
This is new you think to yourself.
Before you can try anything.
An explosion comes from the door knocking you to the ground.
    """)
    slow(Fore.RED + """
████████████████████████████████████
 SCP FOUNDATION INTERNAL ALERT LOG
████████████████████████████████████

> SITE LOCKDOWN FAILURE
> MULTIPLE KETER BREACHES CONFIRMED
> CLASS-D TERMINATION AUTHORIZED
""" + Style.RESET_ALL)
    slow("""
Cold concrete presses against your cheek.
Your ears ring.
Emergency lights flash.
Smoke crawls across the ceiling.
The door now hangs open.
The guards are dead.
You take a LEVEL 1 keycard from one of the guards.
You were never meant to leave the facility alive.
But here is a chance for the impossible.
""")
    input("\nPress ENTER to stand up...")
    hallway()


def hallway():
    slow("""
You survey your surroundings.
There's a door on your left leading to the left hall.
It's labeled with 'Containment, Interrogation, and Armory'
And a door on your right leading to the right hall.
It's labeled with 'Research, Medical, and Cafeteria'
    """)
    if "hallway" not in Visited_Rooms:
        slow("""
Before you can choose a door.
You hear a cry for help from your left.
It's coming from a fellow class-d.
You walk towards the cry but another comes from your right.
It is a researcher.
You only have one medkit, what do you do?
        """)
    else:
        slow("""What do you do?""")
    print("""
1) Help the Class-D
2) Help the Researcher
3) Leave through the right door.
4) Leave through the left door.
    """)
    Visited_Rooms.append("hallway")
    c = input("> ")
    if c == "1" and "hallwayC1" not in Visited_Rooms:
        evaluating_time()
        if "hallwayC2" in Visited_Rooms:
            slow("""
The Class-D is already dead.
            """)
            hallway()
        player["inventory"].remove("medkit")
        game_state["helped class-d"] = True
        slow("""
You run towards the Class-D and quickly bandage him up and give him medicine.
After he stabilized, you slowly clear the rubble and help him up.
He thanks you and before he leaves, he hands you a Level 2 keycard and a Glock with ammo.
        """)
        player["keycard"] = 2
        pick_up_weapon("Glock 17")
        pick_up("ammo")
        Visited_Rooms.append("hallwayC1")
        hallway()
    elif c == "2" and "hallwayC2" not in Visited_Rooms:
        evaluating_time()
        if "hallwayC1" in Visited_Rooms:
            slow("""
The researcher is already dead.
            """)
            hallway()
        slow("""
You run towards the researcher and quickly bandage him up and give him medicine.
After he stabilized, you slowly clear the rubble and help him up.
The researcher thanks you and tells you that there is a Level 2 keycard in the laboratory.
He also tells you that the SD guards might help you if you find them.
Then the researcher runs off.
        """)
        player["inventory"].remove("medkit")
        game_state["foundation_trust"] += 1
        game_state["helped researcher"] = True
        Visited_Rooms.append("hallwayC2")
        hallway()
    elif c == "3":
        evaluating_time()
        right_hall()
    elif c == "4":
        evaluating_time()
        left_hall()
    elif c == "inven":
        inventory_menu()
        hallway()
    else:
        print("""You have already been there.""")
        hallway()


def right_hall():
    slow("""
You enter the door that states 'Research, Medical, and Cafeteria'
It seems safer than the Containment hall.
You look around and find 4 doors.
One leads to the cafeteria where you might be able to get food.
Another leads to the medical bay where you might find medicine, bandages and medkits.
Another leads to the laboratory. No one knows what's going on in there...
Lastly, one leads to the translate_again section of the hall
    """)
    print("""
1) Cafeteria
2) Medical Bay
3) Laboratory
4) Continue into the translate_again section of the hall
    """)
    c = input("> ")
    if c == "1" and "cafeteria" not in Visited_Rooms:
        evaluating_time()
        slow("""
You enter the cafeteria to find half eaten food lying on the tables.
It appears the staff here never bothered to finish the food after the breach.
You can pick up a sandwich and water.
What items do you take?
        """)
        print("""
1) Food
2) Water
3) Both
4) None
        """)
        c = input("> ")
        Visited_Rooms.append("cafeteria")
        if c == "1":
            pick_up("food")
        elif c == "2":
            pick_up("water")
        elif c == "3":
            pick_up("food")
            pick_up("water")
        elif c == "4":
            right_hall()
        elif c == "inven":
            inventory_menu()
        else:
            right_hall()
        right_hall()
    elif c == "2" and "medical_bay" not in Visited_Rooms:
        evaluating_time()
        slow("""
You enter the medical bay in search of medicine.
Some of the cabinets has already been ransacked.
You manage to find a medkit and a container labeled SCP-500
What items do you take?
        """)
        print("""
1) Medkit
2) SCP-500
3) Both
4) None
        """)
        c = input("> ")
        Visited_Rooms.append("medical_bay")
        if c == "1":
            pick_up("medkit")
        elif c == "2":
            pick_up("scp-500")
        elif c == "3":
            pick_up("medkit")
            pick_up("scp-500")
        elif c == "4":
            right_hall()
        elif c == "inven":
            inventory_menu()
        else:
            right_hall()
        right_hall()
    elif c == "3" and "laboratory" not in Visited_Rooms:
        evaluating_time()
        slow("""
You enter the laboratory in search of anything useful.
You find the keycard and some bandages.
What items do you take?
                """)
        print("""
1) Keycard
2) Bandages
3) Both
4) None
                """)
        c = input("> ")
        Visited_Rooms.append("laboratory")
        if c == "1":
            player["keycard"] = 2
        elif c == "2":
            pick_up("bandage")
        elif c == "3":
            player["keycard"] = 2
            pick_up("bandage")
        elif c == "4":
            right_hall()
        elif c == "inven":
            inventory_menu()
        else:
            right_hall()
        right_hall()
    elif c == "4":
        evaluating_time()
        right_hall_2()
    elif c == "inven":
        inventory_menu()
        right_hall()
    else:
        print("""You have already been there.""")
        right_hall()


def left_hall():
    slow("""
You enter the containment hall.
You see dead bodies littered on the ground.
But you must keep moving forward if you want to survive.
    """)
    print("""
1) Move forward
    """)
    c = input("> ")
    if c == "1":
        evaluating_time()
        sector_2_light_containment()
    elif c == "inven":
        inventory_menu()
        left_hall()
    else:
        print("""You have already been there.""")
        left_hall()


def sector_2_light_containment():
    slow("""
You enter the light containment area of sector 2.
You see 4 doors leading to different rooms.
The first door leads to SCP-008 containment cell.
The second door leads to the armory.
The third door leads to the interrogation room.
The last door leads to a different part of the hallway.
Which door do you choose?
    """)
    print("""
1) SCP-008
2) Armory
3) Interrogation room
4) Continue down hallway
            """)
    c = input("> ")
    if c == "1" and "008_containment" not in Visited_Rooms:
        evaluating_time()
        slow("""
You swipe your keycard and the door slowly opens.
Before you step in, you see the body of a Class-D lying there.
You can't tell if he's alive or not.
        """)
        print("""
Do you:
1) Check if he's alive.
2) Leave the room.
        """)
        c = input("> ")
        if c == "2":
            print("You exit the room and the door close behind you.")
            sector_2_light_containment()
        elif c == "1":
            slow("""
You move your way towards the body.
You are about to check his pulse, but the body jerks suddenly.
You leap away as the body rises.
You were about to talk to him, but the way his eyes looked stops you.
He looks like a zombie from...
Before you finish that thought, he lounges at you!
            """)
            game_state["ready"] = False
            result = fight_with_zombie()
            Visited_Rooms.append("008_containment")
            if result:
                slow("""
You manage to fend off the zombie.
You scramble out of the room as fast as possible.
Right after you take a Level 2 keycard.
                """)
                player["keycard"] = 2
                sector_2_light_containment()
            else:
                slow("""
You shove the zombie away, but you are now infected.
You can feel the virus spreading.
You don't have much time left, but you might have a chance.
You have to find SCP-500...
                """)
                game_state["008_infection"] += 1
                player["keycard"] = 2
                sector_2_light_containment()
        elif c == "inven":
            inventory_menu()
            sector_2_light_containment()
        else:
            sector_2_light_containment()
    elif c == "2" and "sector_2_armory" not in Visited_Rooms:
        evaluating_time()
        slow("""
You spot a SD guard under rubble.
He begs to you for a medkit and help.
But he also have better gear then you...
        """)
        print("""
Do you:
1) Help him
2) Shoot him
3) Leave
        """)
        c = input("> ")
        if c == "3":
            sector_2_light_containment()
        elif c == "2":
            Visited_Rooms.append("sector_2_armory")
            slow("""
You watch as he begs for mercy.
But you only care about his gear.
He stops screaming and stares as you raise your gun.
You shoot him and he collapse.
You then loot his body for his gear.
            """)
            game_state["foundation_trust"] -= 2
            pick_up_weapon("MP5")
            pick_up("ammo")
            player["armor_level"] += 1
            sector_2_light_containment()
        elif c == "1":
            if "medkit" in player["inventory"]:
                Visited_Rooms.append("sector_2_armory")
                slow("""
You slowly and carefully lift the rubble off of him.
You then treat his wounds with bandages and medicine.
He recovers and tells you to find his friend in the outpost.
He then hands you some of his ammo.
                """)
                game_state["foundation_trust"] += 1
                game_state["helped sd guard"] = True
                pick_up("ammo")
                player["armor_level"] += 1
            else:
                print("You have to find a medkit!")
                sector_2_light_containment()
        else:
            sector_2_light_containment()
    elif c == "3":
        evaluating_time()
        slow("""
You enter the interrogation room.
The room includes 2 chairs, table, and a very dim light.
You find a medkit and ammo.
        """)
        print("""
What do you take?
1) Medkit
2) Ammo
3) Both
4) None
        """)
        c = input("> ")
        if c == "1":
            pick_up("medkit")
            sector_2_light_containment()
        elif c == "2":
            pick_up("ammo")
            sector_2_light_containment()
        elif c == "3":
            pick_up("medkit")
            pick_up("ammo")
            sector_2_light_containment()
        else:
            sector_2_light_containment()
    elif c == "4":
        evaluating_time()
        left_hall_2()
    elif c == "inven":
        inventory_menu()
        sector_2_light_containment()
    else:
        print("""You have already been there.""")
        sector_2_light_containment()


def right_hall_2():
    slow("""
You enter this part of the hallway.
There are only 2 doors.
One leads to the quarantine zone and the other leads to the security checkpoint.
    """)
    print("""
Where do you go?
1) Quarantine zone
2) Security Checkpoint (Requires a Level 2 Keycard)
    """)
    c = input("> ")
    if c == "1" and "008_quarantine" not in Visited_Rooms:
        evaluating_time()
        Visited_Rooms.append("008_quarantine")
        slow("""
You enter the quarantine room.
The door closes behind you.
Out of the corner of your eye, you see something lounged at you.
        """)
        game_state["ready"] = False
        result = fight_with_zombie()
        if result:
            slow("""
You manage to fend off the zombie.
You scramble out of the room as fast as possible.
Right after you take a Level 2 keycard.
            """)
            player["keycard"] = 2
            pick_up_weapon("USP Tactical")
            pick_up("ammo")
        else:
            slow("""
You shove the zombie away, but you are now infected.
You can feel the virus spreading.
You don't have much time left, but you might have a chance.
You have to find SCP-500...
            """)
            player["keycard"] = 2
            game_state["008_infection"] = 1
            pick_up_weapon("USP Tactical")
            pick_up("ammo")
        right_hall_2()
    elif c == "2":
        evaluating_time()
        sector_2_security_door()
    elif c == "inven":
        inventory_menu()
        right_hall_2()
    else:
        right_hall_2()


def left_hall_2():
    slow("""
You enter this part of the hallway.
You see 3 doors.
The first one leads to the guard outpost.
The second leads to the SCP-035 containment cell.
The last one leads to the security checkpoint.
    """)
    print("""
Where do you go?
1) Outpost
2) SCP-035 containment cell
3) Security Checkpoint (Requires a Level 2 Keycard)
    """)
    c = input("> ")
    if c == "1" and "sector_2_outpost" not in Visited_Rooms:
        evaluating_time()
        slow("""
You enter the outpost and you spot a guard.
You stare at the guard and the guard stares back.
        """)
        if game_state["helped sd guard"]:
            slow("""
The guard greets you warmly.
The guard you saved is already there with him.
They offer you a better gun and ammo.
You ask for a Level 2 Keycard for the checkpoint and they give it to you.
You all share a drink.
You realize to yourself, even in such a grim place,
there can be time for fun.
            """)
            pick_up_weapon("P90")
            pick_up("ammo")
            player["keycard"] = 2
        else:
            slow("""
He raises his gun and you duck for cover.
You aren't going to escape that easily.
            """)
            result = combat("SD Guard", 90, 20, 1, 7, 6, player["armor_level"])
            if result:
                slow("""
The guard collapses to the ground.
You finish him off with a quick bullet to the head.
You then loot the outpost.
You find better gun, ammo, and a Level 2 Keycard.
                """)
                pick_up_weapon("P90")
                pick_up("ammo")
                player["keycard"] = 2
            elif result == "run away":
                slow("""
You ran away from the room and the quickly close the metal door behind you
                """)
                left_hall_2()
            else:
                endings.SD_execution()
    elif c == "2":
        evaluating_time()
        slow("""
You enter the containment cell.
There's supposed to be a white mask in there, but it's missing.
With nothing in there, you leave.
        """)
        left_hall_2()
    elif c == "3":
        evaluating_time()
        sector_2_security_door()
    elif c == "inven":
        inventory_menu()
        left_hall_2()
    else:
        left_hall_2()


def sector_2_security_door():
    if player["keycard"] == 2:
        slow("""
You swipe your keycard and the light turns green and the door opens.
You walk in to find more dead bodies, but there are MTF bodies now.
        """)
        evaluating_time()
        intersection_containment_armory()
    else:
        slow("""
Without the Level 2 Keycard, you can not get through the security door.
You bang on the door hoping to escape, but it doesn't budge.
The noise attracted some unwanted attention.
The door opens but right behind it is a MTF operative.
        """)
        endings.mtf_execution()


def intersection_containment_armory():
    slow("""
You are getting closer to the intersection to different sectors.
There's only one door in front of you.
You swipe your keycard and walk through.
You now see 4 different doors.
The first one leads to SCP-079 Containment Cell
The second leads to the armory.
The third leads to the sound of fighting.
The last leads to the intersection hall.
    """)
    print("""
Which door?
1) SCP-079 Containment Cell
2) Armory
3) Noise of fighting
4) Intersection
    """)
    c = input("> ")
    if c == "1":
        if "079_event" in Visited_Rooms:
            slow("""
The SCP has already been neutralized.
            """)
        evaluating_time()
        slow("""
You enter the containment cell.
You see a old computer on a desk with a face flickering on the display.
The SCP tells you that the only way for you to escape is to keep it on.
It knows everything about you and the foundation.
        """)
        print("""
Do you try to neutralize SCP-079?
1) Yes
2) No
        """)
        c = input("> ")
        if c == "1":
            result = neutralize_079()
            if result:
                game_state["079_neutralized"] = True
            else:
                game_state["079_active"] = True
            Visited_Rooms.append("079_event")
        else:
            slow("""
You follow its advice and leave the room.
            """)
            intersection_containment_armory()
    elif c == "2":
        evaluating_time()
        if game_state["foundation_trust"] >= 1:
            slow("""
The SD Guard allows you to grab a few supplies from the armory.
He thanks you for helping his friends.
            """)
        else:
            slow("""
The SD Guard looks you and some how recognizes you.
He raises his gun and starts shooting.
            """)
            result = combat("SD Guard", 90, 20, 1, 7, 6, player["armor_level"])
            if not result:
                endings.SD_execution()
            elif result == "run away":
                slow("""
You escape the SD Guard and you quickly run out of the room.
                """)
                intersection_containment_armory()
        slow("""
You get a new gun and some ammo.
The guard also hands you some bandages.
        """)
        pick_up("ammo")
        pick_up_weapon("M4AI")
        pick_up("bandage")
        player["armor_level"] += 1
    elif c == "3":
        if "MTFVSCI" in Visited_Rooms:
            slow("The fight is already over.")
            intersection_containment_armory()
        evaluating_time()
        slow("""
You quietly enter the room.
You see the back of a MTF operative in a fire fight with a Chaos Insurgent.
        """)
        print("""
Who do you help?
1) MTF
2) CI
3) LEAVE
        """)
        c = input(">")
        if c == "1":
            slow("""
You raise your gun and start shooting at the Chaos Insurgent.
The MTF operative looks shocked at first up he soon join you in the shooting.
You and the MTF manage to take down the Insurgent.
He thanks you by giving you ammo and some bandages.
Before departing, he tells you to neutralize SCP-079 as it is a danger to everyone.
            """)
            pick_up("ammo")
            pick_up_weapon("bandage")
            Visited_Rooms.append("MTFVSCI")
            game_state["foundation_trust"] += 1
            game_state["ci_trust"] -= 1
            intersection_containment_armory()
        elif c == "2":
            slow("""
The MTF operative hasn't noticed you yet.
You raise your gun and shoot him in the back of his head.
The Chaos Insurgent stops firing and greets you.
You greet him back and he gives you 2 ammo kits.
Before departing, he tells you to neutralize SCP-079 as it is a danger to everyone.
            """)
            pick_up("ammo")
            pick_up("ammo")
            Visited_Rooms.append("MTFVSCI")
            game_state["foundation_trust"] -= 1
            game_state["ci_trust"] += 1
            intersection_containment_armory()
        else:
            Visited_Rooms.append("MTFVSCI")
            intersection_containment_armory()
    elif c == "4":
        evaluating_time()
        intersection_hall()
    elif c == "inven":
        inventory_menu()
        intersection_containment_armory()
    else:
        intersection_containment_armory()


def intersection_hall():
    slow("""
ATTENTION ALL FOUNDATION PERSONAL
THE FOUNDATION HAS SET UP EVACUATION ZONES IN SECTOR 1
ALL REMAINING PERSONALS ARE ORDERED TO HEAD TOWARDS THESE ZONES

CHAOS INSURGENCY MEMBERS HAS INFILTRATED SECTOR 2 HEAVY CONTAINMENT
WE SUSPECT THEY ARRIVED AT THE SECTOR 2 HELIPADS

THE STATUS OF SECTOR 3 IS UNKNOWN
ALL CONTACTS WITH MTF AND PERSONAL ENDED 10 MINUTES AGO.

ALL CLASS-D ARE TO BE TERMINATED IF SPOTTED IN:
SECTOR 2
SECTOR 3
THEY MAY ALSO BE TERMINATED FOR ANYTHING SUSPICIOUS OR IF THEY ARE HOSTILE.
BEST OF LUCK TO ALL
    """)
    slow("""
You now know you can be terminated if you don't go towards Sector 1
But you won't escape the foundation.
You can also go try to make contact with the Chaos Insurgency in Sector 2
But you don't what their motives are.
You can try to escape the foundation through Sector 3
But it's most likely very dangerous.
    """)
    print("""
Which path do you choose?
1) SECTOR-1
2) SECTOR-2-HEAVY-CONTAINMENT
3) SECTOR-3
    """)
    c = input("> ")
    if c == "1":
        evaluating_time()
        sector_1_path()
    elif c == "2":
        evaluating_time()
        sector_2_path()
    elif c == "3":
        evaluating_time()
        sector_3_path()
    elif c == "inven":
        inventory_menu()
        intersection_hall()
    else:
        intersection_hall()


# SECTOR 1 ROUTE----------------------------------------------------:
def scp_173_reaction_game():
    distance = 5
    min_delay = 1.2
    max_delay = 2.5

    slow("\nSCP-173 CONTAINMENT TEST")
    slow("Keep blinking or SCP-173 will move.")
    slow("Press ENTER when prompted.")
    input("Press Enter to Start")

    for i in range(12):
        wait_time = random.uniform(min_delay, max_delay)
        time.sleep(wait_time)

        print("\nBLINK NOW!")
        start = time.time()
        input()
        reaction = time.time() - start

        if reaction <= 0.6:
            print("Blink successful.")
        else:
            distance -= 1
            print("Too slow.")
            print("Concrete scrapes closer...")

        print("Distance remaining:", distance)

        min_delay = max(0.6, min_delay - 0.05)
        max_delay = max(1.2, max_delay - 0.05)

        if distance <= 0:
            return False
    return True


def sector_1_path():
    game_state["route"] = 1
    slow("""
You enter Sector 1.
You spot more signs of life.
Bullet casing litter the floor.


You then enter another door and you see dead bodies.
There are SD Guards, Researchers, MTF, and Class D bodies
    """)
    print("""
Do you loot their bodies?
1) Yes
2) No
    """)
    c = input("> ")
    if c == "2":
        pass
    elif c == "1":
        pick_up("ammo")
        pick_up("bandage")
        game_state["foundation_trust"] -= 1
    elif c == "inven":
        inventory_menu()
        sector_1_path()
    result = scp_173_reaction_game()
    if result:
        evaluating_time()
        slow(f"""
You run away from SCP-173 and quickly close the door behind you.
        """)
        sector_1_hallway()
    else:
        endings.bad_ending_173()


def sector_1_hallway():
    slow("""
After you got away from SCP-173, you can start to hear voices.
You find 3 doors in this hallway.
One leads to SCP-173 containment cell.
The second leads to SCP-999 containment cell.
And the last leads to the translate_again section of the hallway.
    """)
    print("""
Which door?
1) SCP-173 containment
2) SCP-999 containment
3) Continue down the hall
    """)
    c = input(">")
    if c == "1" and "scp-173" not in Visited_Rooms:
        evaluating_time()
        slow("""
You enter the containment cell.
You rummage around and find a Level 3 Keycard.
        """)
        player["keycard"] = 3
        Visited_Rooms.append("scp-173")
        sector_1_hallway()
    elif c == "2" and "scp-999" not in Visited_Rooms:
        evaluating_time()
        slow("""
You enter the containment cell to be hit with the scent of sugar.
You see a small orange blob with 2 big eyes and a big smile.
It radiates happiness and warmth.
You feel a strong urge to hug this little monster.
        """)
        print("""
Do you hug it?
1) Yes
2) No
        """)
        c = input("> ")
        if c == "1":
            endings.secret_999_end()
        elif c == "2":
            slow("""
You wave goodbye and leave the room with a slight smile.
            """)
            sector_1_hallway()
            Visited_Rooms.append("scp-999")
        else:
            sector_1_hallway()
    elif c == "3":
        evaluating_time()
        hallway_sector_1_continue()
    elif c == "inven":
        inventory_menu()
        sector_1_hallway()
    else:
        sector_1_hallway()


def hallway_sector_1_continue():
    if "mtf_squad" not in Visited_Rooms:
        slow("""
You see a MTF squad walking towards you.
They are heavily armed with guns and armor.
You don't know what they will do to you if they find you.
        """)
        print("""
Do you hide?
1) Yes
2) No
        """)
        c = input("> ")
        if c == "1":
            slow("""
You quickly hide in a locker.
The MTF continues running by.
But one of them notices you.
            """)
            endings.mtf_capture()
            Visited_Rooms.append("mtf_squad")
        elif c == "2":
            slow("""
You reveal yourself to the MTF.
The aim their guns at you, but they don't consider you a threat.
They tell you to continue to the extraction point.
            """)
            Visited_Rooms.append("mtf_squad")
        elif c == "inven":
            inventory_menu()
            hallway_sector_1_continue()
        else:
            hallway_sector_1_continue()
    slow("""
You are very close to the exit now.
Before you are 2 doors.
One leads to a room with the label of Records and Information
While the other leads to the sound of gunfire.
    """)
    print("""
Which door do you choose?
1) Records and information
2) Sound of gunfire
    """)
    c = input("> ")
    if c == "1":
        evaluating_time()
        records_room()
    elif c == "2":
        evaluating_time()
        MTFVS008()
    elif c == "inven":
        inventory_menu()
        hallway_sector_1_continue()
    else:
        hallway_sector_1_continue()


def MTFVS008():
    slow("""
You enter the a huge room with the sound of gun fire.
You see MTF facing off against a huge swarm of SCP-008 and possible SCP-049 zombies.
None of them has noticed you yet.
    """)
    print("""
What do you do?
1) Help them
2) Quickly leave
    """)
    c = input("> ")
    if c == "1":
        evaluating_time()
        slow("""
You rush towards the MTF while shooting the zombies.
Before you reach them, a zombie attacks you!
""")
        result = fight_with_zombie()
        if not result:
            slow("""
A SCP-008 zombie bites you on the arm.
            """)
            if game_state["008_infection"] == 0:
                game_state["008_infection"] = 1
        else:
            slow("""
You escape its grasp and you continue to run.
            """)
        slow("""
You join up with the MTF operatives and help them clear out the zombies.
After you finished, they thank you before going deeper into the facility.
        """)
        game_state["foundation_trust"] += 1
        extraction_1_point()
    elif c == "2":
        slow("""
You run away before the zombies or MTF sees you.
But right before leaving, a zombie attacks you!
        """)
        result = fight_with_zombie()
        if not result:
            slow("""
        A SCP-008 zombie bites you on the arm.
                    """)
            if game_state["008_infection"] == 0:
                game_state["008_infection"] = 1
        else:
            slow("""
        You escape its grasp and you continue to run.
                    """)
        game_state["foundation_trust"] -= 1
        extraction_1_point()
    elif c == "inven":
        inventory_menu()
        MTFVS008()
    else:
        MTFVS008()


def extraction_1_point():
    slow("""
You slowly enter an area with multiple guards and researchers.
One of the guards see you can calls you over.
You comply and they tell you to wait while checking your record.
    """)
    if game_state["foundation_trust"] >= 2 and game_state["008_infection"] == 0:
        slow("""
The guard comes back and tells you to take a seat a wait.
The transports are still far away and you will have to wait for them to arrive.
While walking towards a seat, you see the control room.
Inside are foundation personal watching screens that are most likely connected to cameras.
Thanks goodness you didn't do anything too bad while escaping.
All you have to do now is to wait.
        """)
        evaluating_time()
        if game_state["682_escaped"]:
            sector_1_682(game_state["foundation_trust"])
        slow("""
You continue to wait for the transports to arrive.
        """)
        evaluating_time()
        if game_state["682_escaped"]:
            sector_1_682(game_state["foundation_trust"])
        slow("""
You hear an announcement about the transports.
They will arrive in a few minutes.
        """)
        evaluating_time()
        if game_state["682_escaped"]:
            slow("""
SCP-682 breaches containment as the transport park.
You quickly scramble into the transport and take a seat translate_again to another Class-D.
            """)
        slow("""
Finally, the transport departs.
You have managed to escape with your life.
        """)
        endings.foundation_escape()
    else:
        slow("""
The guard comes back from some MTFs.
You ask what's going on but he ignores you.
Instead, he orders the men to open fire.
        """)
        endings.mtf_execution()


def records_room():
    slow("""
You see a rows and rows of files on big wooden shelves.
Each are labeled with either a SCP or an experiment that they have conducted.
You find a folder that stands out.
Instead of stating an experiment or SCP, it reads ●●|●●●●●|●●|●
    """)
    print("""
Do you read the folder for more information or leave the file.
1) Yes
2) No
    """)
    c = input(">")
    if c == "1":
        endings.kidnapped_by_2521()
    elif c == "2":
        slow("""
You put the file back onto the shelf.
You shouldn't know what's inside the folder.
        """)
        slow("""
You now face 2 doors.
You can go towards the continues noise of gunfire and shouts.
Or you can go through the door labeled 'SCP TERMINAL'
        """)
        print("""
Which door do you choose?
1) Sound of gunfire
2) SCP terminal
        """)
        if c == "1":
            evaluating_time()
            MTFVS008()
        elif c == "2":
            evaluating_time()
            terminal()
        elif c == "inven":
            inventory_menu()
            records_room()
    elif c == "inven":
        inventory_menu()
        records_room()
    else:
        records_room()


# SECTOR 2 ROUTE----------------------------------------------------:
def scp_457_fight(player_extinguisher):
    slow("""
You have encountered SCP-457.
A sentient ball of fire that is always in search of fuel.
    """)
    scp_457_strength = 20
    input("Type what appears on the screen to do the action. Press enter to continue")
    while scp_457_strength > 0:
        action = random.randint(1, 2)
        if action == 1:
            print("Type DODGE to dodge SCP-457 attack")
            start_time = time.time()
            c = input("> ").lower()
            end_time = time.time()
            if end_time - start_time > 2 or c != "dodge":
                endings.burned_by_457()
            else:
                print("You dodged his attack!")
        elif action == 2:
            print("Type ATTACK to dodge SCP-457 attack")
            start_time = time.time()
            c = input("> ").lower()
            end_time = time.time()
            if end_time - start_time > 2 or c != "attack":
                print("You missed your chance!")
            else:
                if player_extinguisher:
                    scp_457_strength -= 4
                    print("You use your fire extinguisher!")
                else:
                    scp_457_strength -= random.randint(1, 3)
                    print("You throw some water from a fountain onto it!")
    return True


def sector_2_path():
    game_state["route"] = 2
    slow("""
You enter Sector 2 heavy containment knowing that you will be shot on sight.
Your best hope now is to find the Chaos Insurgency and join their cause.
You will encounter more dangerous SCPs and more heavily armed foundation personal.


You find a body whose face seems to be melted by black acid.
You also find a white mask firmly clenched in his hand.
    """)
    print("""
Do you take the mask?
1) Yes
2) No
    """)
    c = input("> ")
    if c == "1":
        slow("""
You wrench the mask from the bodies hand.
You examine the  mask and find out it looks like a theater mask.
You decide to keep it on you.
        """)
        pick_up("scp-035")
    else:
        slow("""
You decide to leave the mask and continue on your way.
        """)
    evaluating_time()
    sector_2_1_intersection()


def sector_2_1_intersection():
    slow("""
You find yourself in an intersection.
One leads to Class D Cells.
You don't know if anyone is still alive there.
The second leads to SCP-049 containment cell.
The last one leads to a hallway
    """)
    print("""
Which door to you go through?
1) SCP-049 containment
2) CDC
3) Continue to hall
    """)
    c = input("> ")
    if c == "1":
        if "049" in Visited_Rooms:
            sector_2_1_intersection()
        scp_049_hostility = 3
        evaluating_time()
        slow("""
You enter the containment cell to find what seems to be a medieval plague doctor.
Right now, he seems to be doing an experiment on a Class D.
He notices you and asks a question.

Hello sir, how are you feeling?
        """)
        print("""
1) Good, thank you.
2) I'm not doing so well.
        """)
        c = input("> ")
        if c == "1":
            scp_049_hostility -= 1
        else:
            scp_049_hostility += 1
        slow("""
Do you know about the pestilence?
        """)
        print("""
        1) Yes
        2) No
                """)
        c = input("> ")
        if c == "1":
            scp_049_hostility -= 1
        else:
            scp_049_hostility += 1
        Visited_Rooms.append("049")
        if scp_049_hostility == 3:
            result = fight_with_zombie()
            if result:
                slow("""
The plague doctor commemorate your survival and gives you a new keycard and ammo.
And says goodbye while continuing his experiments.
                """)
            else:
                endings.scp_049_kills_you()
        elif scp_049_hostility < 3:
            slow("""
The plague doctor gives you a new keycard and ammo.
And says goodbye while continuing his experiments.
            """)
            pick_up("ammo")
            player["keycard"] = 3
            sector_2_1_intersection()
        else:
            endings.scp_049_kills_you()
    elif c == "2":
        if "cdc" in Visited_Rooms:
            print("You have already been there")
            sector_2_1_intersection()
        Visited_Rooms.append("cdc")
        evaluating_time()
        slow("""
You enter Class D Cells hoping to find other survivors.
You don't have time to explore when you feel the cold barrel of a gun on the back of your head.

DON'T MOVE he says.

You slowly glance backwards to find out that he is a Class D like you.
Around you are 4 Class D who are still alive after the breaches.
        """)
        if game_state["helped class-d"]:
            slow("""
A fifth Class D walks up in front of you, you recognize him as the one you saved in the beginning.
He smiles to you and tells the other Class D that you are friendly.
They are greet you and you briefly chat with them.
You learn that the CI has been temporarily pushed back by the MTF.
That means you will have to face more powerful foundation members.
They give you some equipment which includes a fire extinguisher.
They tell you to use it if you see a fire entity.
            """)
            pick_up("bandage")
            pick_up("ammo")
            pick_up_weapon("HK416")
            game_state["fire_extinguisher"] = True
            slow("""
You start to hear shouting and gunfire nearby.
            """)
            print("""
Do you leave CDC?
1) Yes
2) No
            """)
            c = input("> ")
            if c == "1":
                sector_2_1_intersection()
            else:
                slow("""
MTF swarm the CDC and aim their guns at you and the other Class Ds.
The commander looks at you and order the men to open fire.
                """)
                endings.mtf_execution()
        else:
            slow("""
The Class Ds demand your stuff or you die.
            """)
            print("""
Do you give them your stuff?
1) Yes
2) No
            """)
            c = input("> ")
            if c == "1":
                slow("""
You hand over all your equipment and in turn, they spare your life.
You quickly leave the CDC and back into the hallway.
                """)
                player["inventory"] = []
                player["weapon"] = ["M9 Beretta"]
                player["ammo"] = 6
            else:
                slow("""
You decide to fight back against the Class Ds
                """)
                for i in range(4):
                    result = combat("Class D", 100, 15, 1, 7, 6, player["armor_level"])
                    if result:
                        slow("""
You defeat a Class D, but there are still more to fight.
                        """)
                    elif result == "run away":
                        if 1 == random.randint(1, 4-i):
                            slow("""
You manage to runaway from the hostile Class Ds.
                            """)
                            sector_2_1_intersection()
                    else:
                        endings.death_by_classd()
    elif c == "3":
        evaluating_time()
        slow("""
You decide to continue further into the facility in hopes of escape.
        """)
        hallway_2_sector_2()
    elif c == "inven":
        inventory_menu()
        sector_2_1_intersection()
    else:
        sector_2_1_intersection()


def hallway_2_sector_2():
    slow("""
You now see why this part of the facility is heavy containment.
There are 2 containment cell, one labeled SCP-312 and the other SCP-457.
There's also the heavy armory which has more powerful guns and supplies.
There's also the usual door leading to the translate_again segment of the hall.
    """)
    print("""
Where do you go?
1) SCP-312
2) SCP-457
3) Heavy armory
4) Continue down the hall
    """)
    c = input("> ")
    if c == "1":
        evaluating_time()
        slow("""
You enter a surreal environment. You see grass, flowers and trees.
There are clouds and an artificial sun. It looks like paradise.
You see several items scattered around the fields.
        """)
        print("""
Do you explore?
1) Yes
2) No
        """)
        c = input("> ")
        if c == "1":
            endings.death_by_312()
        else:
            slow("""
You decide to leave the wonderful paradise behind.
Shame you will never see such a thing even in the real world.
            """)
            hallway_2_sector_2()
    elif c == "2":
        if "457" in Visited_Rooms:
            slow("""
Nothing left here to see...
            """)
            hallway_2_sector_2()
        evaluating_time()
        slow("""
You enter the containment cell to find a revolting sight.
A human corpse that's on fire.
You find a keycard behind him and other essentials.
        """)
        print("""
Do you go collect the items?
1) Yes
2) No
        """)
        c = input("> ")
        if c == "1":
            Visited_Rooms.append("457")
            slow("""
You move to grab the items.
But the flame suddenly flare up in intensity.
A pair of eyes comes from the illogical flames.
It looks at you and just says 'FUEL'...
            """)
            result = scp_457_fight(game_state["fire_extinguisher"])
            if result:
                slow("""
You manage to survive the attack from SCP-457
After it retreated, you quickly collect some items before leaving.
                """)
                pick_up("bandage")
                pick_up("ammo")
            else:
                endings.burned_by_457()
        elif c == "2":
            slow("""
You decide to leave the containment cell.
            """)
            hallway_2_sector_2()
        else:
            hallway_2_sector_2()
    elif c == "3":
        evaluating_time()
        slow("""
You enter the heavy armory where a MTF operative is stationed.
He sees you and starts to open fire!
        """)
        result = combat("MTF", 160, 12, 3, 8, 15, player["armor_level"])
        if result:
            pick_up_weapon("Remington 870")
            pick_up_weapon("SCAR-H")
            pick_up("medkit")
            pick_up("ammo")
        elif result == "run away":
            slow("""
You run away from the MTF operative and leave the room as fast as possible.
            """)
            hallway_2_sector_2()
        else:
            endings.mtf_execution()
    elif c == "4":
        evaluating_time()
        sector_2_hall_3()
    elif c == "inven":
        inventory_menu()
        hallway_2_sector_2()
    else:
        hallway_2_sector_2()


def sector_2_hall_3():
    slow("""
You continue through the facility trying to escape desperately.
3 doors, one leads to SCP-2521, and the other leads to SCP-087.
The third door leads to a lot of gunfire, screams and shouting.
You aren't sure if there are Chaos Insurgents behind the door,
but if there is, you will have to make contact before meeting them...
    """)
    print("""
Which door to you go through?
1) SCP-2521 containment
2) SCP-087 containment
3) Towards the fighting
    """)
    c = input("> ")
    if c == "1":
        evaluating_time()
        slow("""
You enter the containment cell just to a file.
It has very interesting title of ●●|●●●●●|●●|●.
        """)
        print("""
Do you read the file?
1) Yes
2) No
        """)
        c = input("> ")
        if c == "1":
            endings.kidnapped_by_2521()
        elif c == "2":
            slow("""
You leave the containment cell.
            """)
            sector_2_hall_3()
        else:
            sector_2_hall_3()
    elif c == "2":
        if "087" in Visited_Rooms:
            print("You already explored the staircase.")
            sector_2_hall_3()
        evaluating_time()
        slow("""
You enter the containment cell expecting the usual design,
but instead, you find a dark staircase.
You spot some items in the stairwell.
        """)
        safe_step = random.randint(1, 4)
        for i in range(safe_step):
            print("""
Do you go down the stairs?
1) Yes
2) No
            """)
            c = input("> ")
            if c == "1":
                slow("""
You decide to continue down the staircase for more items
                """)
                item = random.randint(1, 3)
                if item == 1:
                    pick_up("ammo")
                elif item == 2:
                    pick_up("bandage")
                elif item == 3:
                    pick_up("medkit")
            else:
                slow("""
You leave the staircase to continue finding an escape.
                """)
                Visited_Rooms.append("087")
                sector_2_hall_3()
        endings.trapped_in_087()
    elif c == "3":
        evaluating_time()
        MTFVSCI()
    elif c == "inven":
        inventory_menu()
        sector_2_hall_3()
    else:
        sector_2_hall_3()


def MTFVSCI():
    endings.chaos_escape()


# SECTOR 3 ROUTE----------------------------------------------------:
def sector_3_path():
    game_state["route"] = 3
    slow("""
You enter the most dangerous part of the facility, Sector 3.
The most dangerous SCPs are located here.
Neither the foundation of chaos insurgency dare enter this area in the current circumstances.
You are trying to escape to true freedom where no one dictates your life.
    """)
    endings.scp_682_kills_you()
