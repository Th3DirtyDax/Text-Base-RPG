import os
import Character_Creation
import time
from Player_Character import PlayerCharacter
from races import all_races

def slow_print(text, delay=1.5):
    print(text)
    time.sleep(delay)

# Clear the screen
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

# Prompt to display the introduction screen
def prompt():
    print("="*88)
    time.sleep(1.5)
    print("Welcome to the world of Ultaar...")
    slow_print("Ultaar is a massive world with many kingdoms and countries, you find yourself in\n"
               "the Kingdom of Greymare. A kingdom with a long lineage and strong bloodline of the Greymare\n"
               "family. The Adventurer's Guild in your home city of Brightcliffe has sent you on a quest.")
    time.sleep(1.5)
    print("Your quest is to investigate a mysterious undead presence near Oakfield.")
    slow_print("Find out what you can about this undead presense and slay the creature(s) responsible for \n"
               "causing the unrest in this village.\n"
               "You find your journey beginning in the Golden Oak Tavern.\n")
    print("="*88)
    time.sleep(1.5)
    print("Directions: North/South/East/West")
    print("Commands:\n  go {direction}\n  get {item}\n  exit")
    print("="*88)
    time.sleep(1.5)

# Return the room dictionary
def get_rooms():
    return {
        'Hallway': {'North': 'Tavern', 'West': 'South Suite', 'East': 'South Room'},
        'South Suite': {'East': 'Hallway', 'Item': 'Half-Plate Armor'},
        'South Room': {'West': 'Hallway', 'Item': 'Longsword'},
        'Tavern': {'North': 'North Room', 'West': 'North Suite', 'East': 'Back Corridor', 'South': 'Hallway', 'Item': 'Half-Plate Boots'},
        'North Suite': {'East': 'Tavern', 'Item': 'Knights Bascinet Helmet'},
        'North Room': {'South': 'Tavern', 'Item': 'Iron Banded Shield'},
        'Back Corridor': {'North': 'Kitchen', 'West': 'Tavern', 'South': 'Wine & Ale Cellar'},
        'Wine & Ale Cellar': {'North': 'Back Corridor', 'Item': 'Life Ring'},
        'Kitchen': {'South': 'Back Corridor', 'Monster': 'Zombie'}
    }

# Main game loop
def main():
    clear()
    player = Character_Creation.character_creation()
    prompt()

    rooms = get_rooms()
    vowels = ['a', 'e', 'i', 'o', 'u']
    inventory = []
    current_room = "Hallway"
    msg = ""

    while True:
        time.sleep(1.5)
        print(f"\n{'='*88}")
        print(f"You are in the {current_room}")
        print(f"Inventory: {inventory}")
        print(f"{'='*88}")
        print(msg)

        # Show nearby item
        room_data = rooms[current_room]
        if "Item" in room_data and room_data["Item"] not in inventory:
            item_name = room_data["Item"]
            article = "an" if item_name[0].lower() in vowels else "a"
            if item_name.endswith('s'): article = ""
            print(f"You see {article} {item_name}".strip())

        # Monster encounter
        if "Monster" in room_data:
            if len(inventory) < 6:
                print(f"You were slain by the {room_data['Monster']}!")
            else:
                slow_print("You have encountered a horrific looking man with rotting flesh\n"
                           "peeling away exposing bone and organs.\n"
                           "With each of the items you found, the half-plate allows you to be\n"
                           "shielded from its bites. The shield allow you to deflect its body as\n"
                           "it attempts to slam into you. The Life Ring allows you to ward off\n"
                           "its negative energy and remain a stalwart champion.\n"
                           "Once you are able to push it off with your shield, you find the opening\n"
                           "and plunge your longsword through its skull severing its ability to get back\n"
                           "up and continue the fight. ")
                slow_print(f"Congratulations adventurer! You defeated the {room_data['Monster']}!")
                slow_print("Now you must find the village elder to learn where this creature\n"
                           "may have come from. Onward!")
            break

        # Player input
        user_input = input("\nEnter your move: ").strip()
        if not user_input:
            msg = "No command entered."
            continue

        parts = user_input.split(' ')
        action = parts[0].lower()
        arg = ' '.join(parts[1:]).title() if len(parts) > 1 else ""

        if action == "go":
            if arg in rooms[current_room]:
                current_room = rooms[current_room][arg]
                msg = f"You travel {arg}."
            else:
                msg = "You can't go that way."

        elif action == "get":
            if "Item" in room_data and room_data["Item"] == arg:
                if arg not in inventory:
                    inventory.append(arg)
                    msg = f"{arg} added to inventory."
                else:
                    msg = f"You already have the {arg}."
            else:
                msg = f"{arg} is not here."

        elif action == "exit":
            print("Exiting game...")
            break

        else:
            msg = "Invalid command."

# Start game
if __name__ == "__main__":
    main()
