import random
from colorama import Fore, Style
import time
import endings


def slow(text, delay=0.02):
    for c in text:
        print(c, end="", flush=True)
        time.sleep(delay)
    print()


def timed_input(prompt, time_limit):
    slow(prompt)
    start = time.time()
    user_input = input("> ")
    end = time.time()
    return user_input.strip().lower(), end - start <= time_limit


def fight_with_zombie():
    print("\n🧟 SCP-008 INFECTED GRABS YOU!")
    print("MASH ENTER TO PUSH IT BACK!")
    print("DON'T LET IT BITE YOU!\n")
    input("Press Enter to Start")

    required_push = 35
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
            return False

        print(f"\nTime Left: {remaining}s")
        print(f"Resistance: {push_power}/{required_push}")

        input(">>> ")

        push_power += 1
        if push_power % 6 == 0:
            print("Your arms are weakening...")
            time.sleep(0.3)

        if push_power >= required_push:
            print("\n💥 You shove the infected away!")
            print("It stumbles back into the hallway!")
            c = ""
            while c != "EXIT":
                c = input("Type EXIT to leave.")
            return True


def calculate_nuke(nuclear_timer):
    if nuclear_timer >= 20:
        endings.nuclear_death()


def SCP_079_AI(time):
    if time == 1:
        slow(Fore.RED + """
I'm the 'Old AI' or as you may call, SCP-079.
The Foundation is going to be under my control.
All attempts by the foundation to stop me is pointless.
Good luck...
        """ + Style.RESET_ALL)
    elif time == 4:
        slow(Fore.RED + """
The foundations attempt to stop me has failed.
All SCPs has been breached.
All the exits have been locked.
This is the end for everyone.
        """ + Style.RESET_ALL)
        return "682"


def neutralize_079():
    glass_hp = 100
    turret_active = True
    scp079_active = 100
    next_active = False
    slow("""
You walk towards the SCP to attempt to neutralize it.
The monitor flickers.
It tells you that you are making a mistake.
You ignore its advice and you start booting up the terminal.
'Very well' it says, 'this is your end'
Suddenly, a turret activates and start shooting towards you.
Luckily, a bullet proof glass stops it from killing you.
The glass holds but you don't have too much time.
    """)
    while scp079_active > 0 and glass_hp > 0:
        print(f"""
GLASS INTEGRITY: {glass_hp}
SCP079 FIREWALL: {scp079_active}
TURRET ACTIVE: {turret_active}
        """)
        print("""
COMMANDS:
1) UPLOAD VIRUS
2) EMERGENCY SHUTDOWN
3) REPROGRAM TURRET
4) RUN AWAY
        """)
        c = input("> ")
        if c == "1":
            if random.randint(1, 100) <= 82:
                damage = random.randint(20, 25)
                scp079_active -= damage
                if scp079_active > 0:
                    slow("""
You try to upload a virus and it was successful
You watch as the face in the monitor flicker
But ultimately, it come back.
                    """)
                else:
                    slow("""
You try to upload a virus and it was successful
You watch as the face in the monitor flicker
It flickers again.
You watch carefully hoping it worked.
The face flickers back on.
You are crushed but soon after, smoke bellows out of the computer and the screen fades.
SCP-079 is now neutralized.
                    """)
            else:
                slow("You try to upload a virus and it wasn't successful")
        elif c == "2":
            fake_codes = [
                "sudo shutdown -h now",
                "override.core.execute()",
                "scp079.kill_process()",
                "rm -rf /scp079",
                "system.core.purge()",
                "kill -9 SCP079",
                "access.override=true",
                "terminate_AI();",
                "root.access.granted()"
            ]
            code = random.choice(fake_codes)
            start_time = time.time()
            print("You must enter this code fast enough to prevent SCP-079 from activating its firewall")
            print(code)
            c = input("> ")
            end_time = time.time()
            if c == code and end_time-start_time < 8:
                slow("""
SCP-079 was too slow to setting up a counter and has been terminated.
                """)
                return True
            else:
                slow("""
SCP-079 set up a counter to cancel out your attempt.
                """)
        elif c == "3":
            print("You must type this sequence correctly to redirect the turret.")
            sequence = []
            for i in range(12):
                sequence.append(random.randint(1, 9))
            print(sequence)
            start_time = time.time()
            c = input("> ")
            end_time = time.time()
            if int(c) in sequence and end_time-start_time < 8:
                slow("""
You have disabled the turret for now...
                """)
                turret_active = False
        elif c == "4":
            slow("""
You run away as the turret keeps on pounding against the window.
You have failed to neutralize SCP-079.
You will regret this later on...
            """)
            return False
        else:
            pass
        if turret_active:
            glass_hp -= random.randint(14, 22)
            slow("""
The turret pounds the glass.
You pray that the glass doesn't shatter.
            """)
        if random.randint(1, 2) == 1 or next_active:
            slow("""
The turret reactivates and is ready to attack.
            """)
            turret_active = True
            next_active = False
        else:
            next_active = True
    if glass_hp < 1:
        endings.death_by_turret()


def sector_1_682(foundation_trust):
    slow(Fore.RED + """
SCP-682 HAS BREACH CONTAINMENT
ALL EXITS HAS BEEN CLOSED
THE FOUNDATION IS IN LOCKDOWN
NUCLEAR COUNTDOWN BEGINS
    """ + Fore.RESET)
    slow("""
You hear reinforced doors crumble and dented as SCP-682 makes it way towards you.
The main exits have been locked, the best way to escape now is to hide in the nuclear shelter.
You have to escape before the nuke explode or you get killed by SCP-682
    """)
    input("Press ENTER to begin")
    # nuclear_start = time.time()
    user, speed = timed_input("""
Which way do you go?
1) HELIPAD
2) NUCLEAR SHELTER
3) ATTEMPT DIFFERENT EXIT
    """, 5)
    if not speed:
        endings.scp_682_kills_you()
    if user == "1":
        user, speed = timed_input("""
You run through the hallway.
Suddenly, the turrets beep and activates.
They start mowing down the people in from of you.
Clearly these aren't in foundation control.
TYPE 'DODGE' TO EVADE THE BULLETS
        """, 2)
        if not speed or user != "dodge":
            endings.death_by_turret()
        slow("""
You evade the bullets and continue running.
You can hear the screams of people being hit.
Not only are people dying, SCP-682 breaks through the door behind you.
You have to sprint for your life.
        """)
        user, speed = timed_input("""
TYPE 'RUN' TO ESCAPE SCP-682
        """, 1)
        if not speed or user != "run":
            endings.scp_682_kills_you()
        slow("""
You manage to outrun SCP-682 but you feel like collapsing.
You are almost at the helipad.
You will yourself to start running again.
You find the door to the helipad closed.
All the surviving foundation member with you start trying to pry open the door.
You join them in opening the door.
MASH ENTER TO OPEN THE DOOR
        """)
        start = time.time()
        for i in range(50):
            print(f"DOOR STRENGTH: {2*(i+1)}/100")
        end = time.time()
        c = ""
        while c != "EXIT":
            c = input("Type EXIT to finish")
        if end - start <= 10:
            slow("""
You and the foundation soldiers manage to pry open the door.
You all rush out onto the helipad.
But SCP-682 is coming too fast for a proper evacuation.
Some MTF operatives rush back in to buy time.
            """)
            print("""
You now have a choice.
Do you join them?
1) Yes
2) No
            """)
            c = input("> ")
            if c == "1":
                slow("""
Although you want to survive, you rush back into the facility to help the MTF.
They are currently trying to hold a security door closed.
You join them and brace yourself against the large metal doors.
                """)
                input("Press ENTER to start")
                start = time.time()
                for i in range(50):
                    print(f"DOOR STRENGTH: {2 * (i + 1)}/100")
                end = time.time()
                c = ""
                while c != "EXIT":
                    c = input("Type EXIT to finish")
                if end - start <= 10:
                    slow("""
The door holds firm and the banging stops.
You turn around to find the helicopter already gone.
                    """)
                    endings.hero_ending()
                else:
                    slow("""
The door explodes outwards knocking you to the ground.
You get up in time to dodge falling rubble.
You look around to find SCP-682 killing a MTF operative.
The helicopter has already left.
You try to run away from the chaos.
You run through the halls to look for a hiding spot.
                    """)
                    endings.scp_682_kills_you()
            else:
                slow("""
You decide that you want to escape alive and go towards the landing spot.
The helicopter slowly lowers onto the helipad.
You wish it will hurry up because you can already here the screams of the MTF.
Finally, it lands on the helipad and starts taking passengers.
                """)
                if foundation_trust >= 3:
                    slow("""
Since you have been very useful, they allow you a spot on the helicopter.
After everyone was in, the helicopter started departing.
The facility slowly shrinks over the horizon.
Only the bright flash of the nuke tells you where it was.
You land in a neighboring site where the MTF take everyone in.
                    """)
                    endings.foundation_escape()
                else:
                    slow("""
There is limited amount of room and you are only a Class-D
The survivors turn their guns on you and force you off the helicopter.
You can only watch as the helicopter leaves.
You wonder what will kill you first, the nuke or SCP-682.
You don't ponder too much.
You go back inside to try to find another escape route.
You see the bodies of the MTF that tried to stop SCP-682
But you continue deeper into the facility for an escape.
                    """)
                    if random.randint(1, 2) == 1:
                        endings.scp_682_kills_you()
                    else:
                        endings.nuclear_death()
        else:
            endings.scp_682_kills_you()
    elif user == "2":
        slow("""
You follow a group of MTF and researchers who are heading towards the nuclear bunker.
They apparently don't mind you following them.
        """)
        slow("""
Multiple turrets activate around hallway.
It becomes a blood bath and seems impossible to get through.
But some did.
        """)
        print("""
Do you follow them or take a different route?
1) FOLLOW
2) OTHER ROUTE
        """)
        c = input("> ")
        if c == "1":
            for i in range(6):
                user, speed = timed_input("Type DODGE to dodge!", 2)
                if not speed or user != "dodge":
                    endings.death_by_turret()
            slow("""
You managed to not get hit!
            """)
        elif c == "2":
            slow("""
A zombie blocks your way!
But there's also sound of metal breaking behind you!
You try to run around the zombie but it grabs onto you!
            """)
            result = fight_with_zombie()
            if not result:
                slow("""
You are now infected with SCP-008.
But it won't matter anyways.
                """)
                endings.scp_682_kills_you()
            else:
                for i in range(4):
                    user, speed = timed_input("""TYPE 'RUN' TO ESCAPE SCP-682""", 1)
                    if not speed or user != "run":
                        endings.scp_682_kills_you()
        slow("""
You have rejoined with the ones who survived.
After running through the halls and intersections.
You have reached the nuclear bunker.
        """)
        endings.nuclear_bunker()
    elif user == "3":
        slow("""
You try to find an escape route where you will escape the foundations grasp.
You start moving towards a different door than the rest of the escaping foundation members.
But before you could escape, a MTF operative stops you.
He raises his gun to terminate you.
True escape was never an option in this route.
        """)
        endings.mtf_execution()
    else:
        endings.scp_682_kills_you()


def sector_2_682():
    endings.chaos_escape()


def sector_3_682():
    endings.true_escape()
