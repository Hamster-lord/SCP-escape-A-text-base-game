import sys
import time


def slow(text, delay=0.02):
    for c in text:
        print(c, end="", flush=True)
        time.sleep(delay)
    print()


def end_game():
    slow("\n--- SESSION TERMINATED ---")
    sys.exit()


def bad_ending_173():
    slow("""
SCP-173 moves.

You hear the scrape of concrete.

Too fast.

Too close.

Your vision snaps sideways.

A sharp crack echoes through the corridor.

Everything goes black.

ENDING: STATUE VICTIM
STATUS: NECK FRACTURE
""")
    end_game()


def bad_ending_096():
    slow("""
You look up.

For less than a second.

That was enough.

SCP-096 freezes.

Then screams.

The sound pierces your skull.

It charges.

You try to run.

You don't get far.

ENDING: SHY GUY TERMINATION
STATUS: BODY UNRECOVERABLE
""")
    end_game()


def bad_ending_106():
    slow("""
You follow the screaming.

It grows louder.

Closer.

Until you realize...

It is your own.

The walls close in.

Rust burns your skin.

Your mind breaks long before your body.

ENDING: POCKET DIMENSION LOST
STATUS: MISSING — PRESUMED DEAD
""")
    end_game()


def infected_with_610():
    slow("""
You start feeling rashes and itches across your skin.
You feel something wrong with your organs but you are helpless.
You watch as your arms mutate before your eyes.
You try to scream, but your lungs aren't functioning.
All you can do is watch yourself transform.

STATUS: SPECIMEN OF SCP 610
ENDING: SCP 610 MUTATION
    """)
    end_game()


def mtf_capture():
    slow("""
Flashlights blind you.

Shouting.

Gun barrels surround your face.

"ON YOUR KNEES!"

You comply.

A needle pierces your neck.

Your memory fades.

You wake up in a cell.

A NEW NUMBER is printed on your uniform.

ENDING: RECAPTURED
STATUS: CLASS-D RESET
""")
    end_game()


def foundation_escape():
    slow("""
Foundation evacuation convoy extracts survivors.

You are processed.

Debriefed.

Given amnesty... temporarily.

They assign you to anomaly cleanup operations.

You are free.

But never safe.

ENDING: FOUNDATION ASSET
STATUS: CONTROLLED FREEDOM
""")
    end_game()


def chaos_escape():
    slow("""
Chaos helicopter descends.

Ropes drop.

You climb aboard.

Gunfire rains below.

They hand you black tactical gear.

A new identity.

A new war.

ENDING: CHAOS DEFECTOR
STATUS: HOSTILE OPERATIVE
""")
    end_game()


def chaos_betrayal():
    slow("""
Chaos troops escort you.

They stop suddenly.

Weapons raise.

"You were never part of extraction."

Gunfire erupts.

You collapse.

ENDING: DISPOSABLE ASSET
STATUS: TERMINATED BY CHAOS
""")
    end_game()


def true_escape():
    slow("""
You reach the surface gate.

Keycard accepted.

Steel doors open.

Sunlight burns your eyes.

Fresh air fills your lungs.

No alarms.

No chains.

No orders.

You walk into the unknown.

For the first time...

Nobody is watching.

ENDING: TRUE ESCAPE
STATUS: LOCATION UNKNOWN
""")
    end_game()


def possessed_035():
    slow("""
You place the mask on your face.

It feels warm.

Comforting.

Your thoughts fade.

A new voice speaks through you.

Smiling.

Laughing.

Plotting.

You exit the room.

Not human anymore.

ENDING: SCP-035 HOST
STATUS: CONTAINMENT FAILURE
""")
    end_game()


def apocalypse_682():
    slow("""
Containment fails.

SCP-682 breaches the surface.

Military forces retreat.

Cities burn.

Emergency broadcasts flood the world.

Humanity loses containment.

ENDING: XK-CLASS EVENT
STATUS: EXTINCTION SCENARIO
""")
    end_game()


def hero_ending():
    slow("""
You and the MTF had gotten everyone time to escape.

At the cost of your own lives.

The remaining MTF offers you some drinks and snacks while you wait for the end.

You watch as the time goes down to 0.

A bright flash and you are now dead.

ENDING: HERO OF THE SITE
STATUS: INSTANTLY VAPORIZED BY NUCLEAR WARHEAD
    """)
    end_game()


def nuclear_death():
    slow("""
T-MINUS 1 MINUTE

There isn't enough time.

You continue swiping key pads in hope of finding an exit.

But it's too late.

You are instantly vaporized by the nuke

ENDING: NUCLEAR DEATH
STATUS: VAPORIZED
    """)
    end_game()


def secret_999_end():
    slow("""
SCP-999 bounces toward you.

It hugs you.

Warmth floods your chest.

Fear disappears.

You sit together.

Laughing.

For a moment...

Everything is okay.

The Foundation later finds you both.

They let you go.

ENDING: JOYFUL ANOMALY
STATUS: MENTAL TRAUMA HEALED
""")
    end_game()


def infected_with_008():
    slow("""
Your vision starts to weaken.

You start coughing violently.

You collapse to the ground with a tremendous headache.

You consciousness slowly fades as 008 takes over.

Now that you are close to turning, 

you close your eyes and loss consciousness.

ENDING: INFECTED
STATUS: TRANSFORMED INTO A ZOMBIE OF SCP-008
    """)
    end_game()


def trapped_in_087():
    slow("""
You continue to hear children crying.

And you can catch glimpses of a white face.

You try to climb back up the stairs, but...

It's too late.

You scream as the white face draws closer.

ENDING: TRAPPED IN SCP-087
STATUS: UNKNOWN
    """)
    end_game()


def death_by_classd():
    slow("""
You were outmatched by the Class Ds in CDC.

One of them stabs you through the chest and then shoots you in the head.

You die quickly.

ENDING: CLASS-D BETRAYAL
STATUS: STAB WOUND AND BULLET TO THE HEAD
    """)
    end_game()


def mtf_execution():
    slow("""
You try to fight back against the MTF but they are too well trained.

You try to get away but you are gunned down by the MTF.

ENDING: SHOT BY MTF
STATUS: TERMINATED
    """)
    end_game()


def SD_execution():
    slow("""
You try to fight back against the SD Guard but they are too well trained.

You try to get away but you are gunned down by the SD Guard.

ENDING: SHOT BY SD GUARD
STATUS: TERMINATED
    """)
    end_game()


def death_by_ci():
    slow("""
You try to make contact with the Chaos Insurgency.

But your appearance surprises them and you are took down by a bullet.

ENDING: SHOT BY CHAOS INSURGENCY
STATUS: TERMINATED BY CHAOS
    """)
    end_game()


def burned_by_457():
    slow("""
Everything seemed normal.

Suddenly you start burning all over.

You are engulfed in flames and your skin melts.

You then lose control of your limbs.

You still walk but no longer alive.

STATUS: WALKING TORCH
ENDING: BURNING TO ASHES
    """)
    end_game()


def death_by_312():
    slow("""
A vortex sucks you into the sky.

Before you know it, you are stung and paralyzed.

Jellyfish tentacles drag you into its mouth.

STATUS: EATEN
ENDING: ENCOUNTER WITH SCP 312
    """)
    end_game()


def kidnapped_by_2521():
    slow("""
You read ●●|●●●●●|●●|●, but suddenly you feel something behind you.

You turn around to see a mass of black stringy objects?

Before you comprehend what you are looking at, it takes the document from you.

It then mauls you to death so quick that you can't call for help.

ENDING: KIDNAPPED
STATUS: UNKNOWN
    """)
    end_game()


def death_by_turret():
    slow("""
You were gunned down by the automatic turret.

Death was mostly painless and quick.

Your body is now unrecognizable with the bullet holes and wounds.

ENDING: GUNNED DOWN BY TURRET
STATUS: TERMINATED BY AUTO TURRET
    """)
    end_game()


def nuclear_bunker():
    slow("""
You enter the nuclear shelter.

You watch as the door closes and the time reach 0.

You close your eyes.

After a while, nothing happens.

You open your eyes and then a flash and bang disorients you.

ENDING: HID IN NUCLEAR BUNKER
STATUS: ALIVE
    """)
    end_game()


def scp_682_kills_you():
    slow("""
You turn the corner.

Everything goes silent.

Then you hear it.

Heavy breathing.

Metal bending.

Concrete cracking.

SCP-682 steps into the hallway.

Its eyes lock onto you.

You try to run.

Your legs feel heavy.

It moves faster than anything should.

The last thing you see is its massive shadow covering you.

ENDING: TERMINATED BY SCP-682
STATUS: CLASS-D NEUTRALIZED
""")
    end_game()


def scp_049_kills_you():
    slow("""
SCP-049 walks up to you.

He slowly places his hand on your chest.

You instantly die.

ENDING: TERMINATED BY SCP-049
STATUS: TURNED INTO SCP-049 ZOMBIE
    """)
    end_game()
