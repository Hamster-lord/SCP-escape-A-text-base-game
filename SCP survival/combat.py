import random
from player import player
from story import *


def add_health(amount):
    if player["hp"] + amount > 100:
        player["hp"] = 100
    else:
        player["hp"] += amount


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


weapons = {
    "M9 Beretta": [18, 1, 85],
    "Glock 17": [20, 1, 88],
    "USP Tactical": [22, 1, 90],

    "MP5": [10, 3, 78],
    "P90": [11, 4, 72],
    "Vector CRB": [13, 4, 80],

    "M4A1": [45, 1, 85],
    "HK416": [50, 1, 88],
    "SCAR-H": [55, 1, 82],

    "Remington 870": [65, 1, 60],

    "Foundation AR-12": [75, 1, 70],
    "Scranton Pulse Rifle": [90, 1, 95]
}


def combat(enemy_name, enemy_hp, enemy_damage, enemy_shots, enemy_aim, enemy_mag, armor_level):
    damage_reduct = armor_level * 2
    print("What gun are you going to use?")
    print(player["weapon"])
    c = input("> ")
    while c not in player["weapon"].lower():
        print("What gun are you going to use?")
        print(player["weapon"])
        c = input("> ")
    gun_stats = weapons[c]
    player_damage = gun_stats[0]
    player_shots = gun_stats[1]
    player_accuracy = gun_stats[2]
    print("\n⚔ ENCOUNTER:", enemy_name)
    enemy_reloading = False
    total_enemy_shots = 0

    while enemy_hp > 0 and player["hp"] > 0:

        print("\n--------------------")
        print(enemy_name, "HP:", enemy_hp)
        print("Your HP:", player["hp"])
        print("Ammo:", player["ammo"])
        print("--------------------")

        print("""
Choose Action:

1) Shoot
2) Take Cover
3) Run
4) Use Item
5) Switch Gun
""")

        choice = input("> ")

        # SHOOT
        if choice == "1":

            if player["ammo"] <= 0:
                print("CLICK — Out of ammo!")
            else:
                if player_shots > player["ammo"]:
                    player_shots = player["ammo"]
                print("You have", str(player_shots), "shots")
                for i in range(player_shots):
                    if player_accuracy >= random.randint(1, 100) and player["skill"] >= random.randint(1, 10):
                        if enemy_reloading:
                            if player["skill"] >= random.randint(1, 15):
                                player["ammo"] -= 1
                                player_damage = player_damage + random.randint(-5, 5)
                                enemy_hp -= player_damage
                                print("You deal", player_damage, "damage!")
                        else:
                            player["ammo"] -= 1
                            player_damage = player_damage + random.randint(-5, 5)
                            enemy_hp -= player_damage
                            print("You deal", player_damage, "damage!")
                    else:
                        player["ammo"] -= 1
                        print("You missed your shot!")
                for i in range(enemy_shots):
                    if enemy_aim >= random.randint(1, 10):
                        player["hp"] -= enemy_damage - damage_reduct
                        print(enemy_name, "hits you for", enemy_damage)
                        print("But you armor reduces that to " + str(enemy_damage - damage_reduct) + ".")
                    else:
                        print("The", enemy_name, "missed!")
                    total_enemy_shots += 1
                if total_enemy_shots >= enemy_mag:
                    enemy_reloading = True
                    total_enemy_shots = 0
                else:
                    enemy_reloading = False

        # COVER
        elif choice == "2":
            print("You take cover.")
            for i in range(enemy_shots):
                if enemy_aim >= random.randint(1, 10):
                    player["hp"] -= enemy_damage - damage_reduct
                    print(enemy_name, "hits you for", enemy_damage)
                    print("But you armor reduces that to " + str(enemy_damage - damage_reduct) + ".")
                else:
                    print("The", enemy_name, "missed!")
                total_enemy_shots += 1
            if total_enemy_shots >= enemy_mag:
                enemy_reloading = True
                total_enemy_shots = 0
            else:
                enemy_reloading = False

            continue

        # RUN
        elif choice == "3":
            print("You try to run away")
            if enemy_reloading:
                print("You got away while the enemy was reloading!")
                return "run_away"
            else:
                for i in range(enemy_shots):
                    if enemy_aim >= random.randint(1, 10):
                        player["hp"] -= enemy_damage - damage_reduct
                        print(enemy_name, "hits you for", enemy_damage)
                        print("But you armor reduces that to " + str(enemy_damage - damage_reduct) + ".")
                    else:
                        print("The", enemy_name, "missed!")
                if player["hp"] > 0:
                    return "run_away"
                else:
                    return False

        # ITEM
        elif choice == "4":
            if len(player["inventory"]) > 0:
                print(player["inventory"])
                print("What item do you want to use?")
                c = input("> ")
                if c in player["inventory"]:
                    use_item(c)
            else:
                print("You have nothing to use!")

        elif choice == "5":
            print("What gun are you going to use?")
            print(player["weapon"])
            c = input("> ")
            while c not in player["weapon"]:
                print("What gun are you going to use?")
                print(player["weapon"])
                c = input("> ")
            gun_stats = weapons[c]
            player_damage = gun_stats[0]
            player_shots = gun_stats[1]
            player_accuracy = gun_stats[2]
    if player["hp"] <= 0:
        return False

    print(enemy_name, "defeated!")
    return True
