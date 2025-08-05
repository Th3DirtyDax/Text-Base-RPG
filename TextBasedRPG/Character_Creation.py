import os
import time
from Player_Character import PlayerCharacter
from races import all_races
from classes import all_classes


# Character creation
def character_creation():
    # Loop for character creation
    while True:

        # Request the players name
        player_name = input("\nWhat is your name brave adventurer?\n")
        time.sleep(1.5)

        # Request the players race
        # player Race (validated loop)
        while True:
            # print all races from races.py for player to see
            print("Available Races:")
            for race_name in all_races:
                print(f"- {race_name}")
            time.sleep(1.5)

            # Request a race to play then store it
            chosen_race_name = input("Choose a Race: \n").title()
            # Check if choice is in the list of races.
            if chosen_race_name in all_races:
                # if it is, store it
                player_race = all_races[chosen_race_name]
                # Tell player what they chose then display racial stats and abilities
                print(f"You have selected to be a: {player_race.name}")
                player_race.display_info()
                # confirm selection
                confirm = input("\nWould you like to use this race? (Yes/No): ").strip().lower()
                # if yes, break out and continue to class selection
                if confirm == "yes":
                    break
                # if no, try another option
                elif confirm == "no":
                    print("Let's try a different race.\n")
                else:
                    print("Please enter 'Yes' or 'No'.")
            else:
                print("Invalid race. Please select a valid race from the list.")

            time.sleep(1.5)

        # Request the players class
        # player Class (validated loop)
        while True:
            print("\nAvailable Classes:")
            for class_name in all_classes:
                print(f"- {class_name}")
            time.sleep(1.5)

            # request a class to play then store it
            player_class_name = input("Choose a Class: \n").title()
            # check if class is in list from classes.py
            if player_class_name in all_classes:
                # if selection is valid, store it and display class info of players choice
                player_class = all_classes[player_class_name]
                print(f"You have selected to be a: {player_class.name}")
                player_class.display_info()
                # confirm if player wants this class. if yes, break out and continue
                confirm = input("\nWould you like to play this class? (Yes/No): ").strip().lower()
                if confirm == "yes":
                    break
                # if no, display choices again
                elif confirm == "no":
                    print("Let's try a different class.\n")
                else:
                    print("Please enter 'Yes' or 'No'.")
            else:
                print("Invalid class. Please select a valid class from the list.")

            time.sleep(1.5)

        # Verify character creation
        print(f"Your name is {player_name}.\n"
              f"Your race is {player_race.name}.\n"
              f"Your class is {player_class.name}.\n")
        time.sleep(1.5)

        # Finalize character selections
        character_confirm = input("Is this all correct? (Yes/No)\n").lower()
        time.sleep(1.5)

        while True:
            # Show available stats
            available_stats = [16, 14, 12, 10, 10, 8]
            attributes = ["Strength", "Dexterity", "Constitution", "Intelligence", "Wisdom", "Charisma"]
            assigned_stats = {}

            # the player assigns their stat choices
            for value in available_stats:
                while True:
                    print(f"\nAvailable Attributes: {[attr for attr in attributes if attr not in assigned_stats]}")
                    choice = input(f"Where do you want to assign the value {value}? ").title()
                    if choice in attributes and choice not in assigned_stats:
                        assigned_stats[choice] = value
                        break
                    else:
                        print("Invalid Choice or already assigned.")

            # show the new attribute summary
            time.sleep(1.5)
            print("\nYou assigned stats:")
            for attr in attributes:
                print(f"{attr}: {assigned_stats[attr]}")

            time.sleep(1.5)
            # confirm the stat assignment
            confirm = input("Do you want to keep these stats? (Yes/No): ").strip().lower()
            if confirm == "yes":
                break
            else:
                print("Let's try again.\n")

        # If no, request what needs to be altered.
        if character_confirm == "yes":

            # store player character creation information
            player = PlayerCharacter()
            player.stats = assigned_stats.copy()
            player.race = player_race
            player.player_class = player_class
            player.name = player_name
            player.apply_race_bonuses(player_race)

            print(f"\n{player_name}, you are entering a world of magic and monsters.\n"
                  f"{player_race.name}s are part of a blended society here.\n"
                  f"Your limits as a {player_class.name} will be tested and pushed to their\n"
                  f"breaking point. Will you survive your adventures?\n")
            time.sleep(1.5)


            return player
        # make the changes the player wishes to change
        elif character_confirm == "no":
            print("Let's make your changes...\n")
            time.sleep(1.5)
            # The loop will restart and all info will be requested again.
        else:
            print("Please enter 'Yes' or 'No'.")
            time.sleep(1.5)


