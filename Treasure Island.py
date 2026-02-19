print("Welcome to Treasure Island, Your mission is to find the treasure.")
print("You're at a crossroad, Do you want to go Left or Right?")

left_or_right = input()
if left_or_right == "Left".lower():
    print("Swim or Wait?")
elif left_or_right == "Right".lower():
    print("Fall into a hole. Game Over")

swim_or_wait = input()
if swim_or_wait == "Swim".lower():
    print("Attacked by trout. Game Over")
elif swim_or_wait == "Wait".lower():
    print("Which door?")

red_blue_yellow = input()
if red_blue_yellow == "Red".lower():
    print("Burned by fire. Game Over")
elif red_blue_yellow == "Blue".lower():
    print("Eaten by beasts. Game Over")
elif red_blue_yellow == "Yellow".lower():
    print("You Win!")
else:
    print("Game Over")
