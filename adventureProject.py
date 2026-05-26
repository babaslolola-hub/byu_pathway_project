# Text based adevnture game
# I added multiple branching paths and make the game more creative and interactive

print("Welcome to the forest adventure game!")
print("You are walking through a dark forest. In front of you are two items: MATCH and FLASHLIGHT")

choice1 = input("pick your choice: MATCH or FLASHLIGHT ").lower()
#level 1: Part 1
if choice1 == "match":
        print("Pick up the march and strike it.The forest is illuminated....Grizzly bear appears! and match burns out")
        #level: 2
        choice2 = input("Do you RUN ,HIDE or FIGHT.")
        if choice2 == "run":
                print("You made your way to a river and found a boat.")
        elif choice2 == "hide":
                print("You found a treasure inside the forest.")
        elif choice2 == "fight":
                print("You are conquered!")
    #level 3
        choice3 = input("Do you use a BOAT or SWIM.").lower()
        if choice3 == "boat":
                print("You made it to the village. congratualation!")
        elif choice3 == "swim":
                print("You are drowned. Game over !")

#LEVEL 1: FLASHLIGHT PART
#level1
elif choice1 == "flashlight":
        print("You turn on the light and see safe paths through the forest.")
        choice2 = input("Do you FOLLOW path, CLIMB hill or EXPLORE trees").lower()
        #level 2
if choice2 == "follow":
        print("You find a hut where there is treasure. You choose GOLD or IRON")
elif choice2 == "climb":
        print("You find a cabin")
elif choice2 == "explore":
        print("You find a hidden snake nest. Game over!")
        
        #level 3
choice3 = input("You open treasure and pick either GOLD or IRON").lower()
if choice3 == "gold":
        print("You won . congratulations!")
elif choice3 == "iron":
        print("Game over!")




