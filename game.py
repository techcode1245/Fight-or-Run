import random 

player_health = 100

while player_health > 0:
    enemy_damage = random.randint(10, 50)
    fight_run = input("You want to fight or run? ")

    if fight_run == "fight":
        player_health = player_health - enemy_damage

    elif fight_run == "run":
        player_health = player_health - 10

    print(f"Your Health is - {player_health}")
