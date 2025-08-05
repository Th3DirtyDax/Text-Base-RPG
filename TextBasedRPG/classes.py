# Fighter Class
class Fighter:
    name = "Fighter"
    description = ("Fighters rule many battlefields. Questing knights, royal champions, elite soldiers, \n"
                   "and hardened mercenaries—as Fighters, they all share an unparalleled prowess \n"
                   "with weapons and armor. And they are well acquainted with death, both meting it \n"
                   "out and defying it.\n")
    proficiency_bonus = 2
    starting_hp = 12
    starting_equipment = ["Longsword", "shortbow", "Scale Maile Amor"]
    starting_gold = 25
    abilities = ["Second Wind: Recover a small amount of HP once per battle."]

    @classmethod
    def display_info(cls):
        print(f"{cls.name}: {cls.description}")
        print(f"Proficiency Bonus: {cls.proficiency_bonus}")
        print(f"Abilities: {', '.join(cls.abilities)}")

# Paladin Class
class Paladin:
    name = "Paladin"
    description = ("Paladins are united by their oaths to stand against the forces of annihilation and \n"
                   "corruption. Whether sworn before a god’s altar, in a sacred glade before nature \n"
                   "spirits, or in a moment of desperation and grief with the dead as the only witnesses, \n"
                   "a Paladin’s oath is a powerful bond. It is a source of power that turns a devout \n"
                   "warrior into a blessed champion.\n")
    proficiency_bonus = 2
    starting_hp = 12
    starting_equipment = ["Warhammer", "Shield", "Scale Mail of Devotion"]
    starting_gold = 25
    abilities = ["Divine Sense: Advantage on Attack Rolls against celestials, fiends, and undead.\n"]

    @classmethod
    def display_info(cls):
        print(f"{cls.name}: {cls.description}")
        print(f"Proficiency Bonus: {cls.proficiency_bonus}")
        print(f"Abilities: {', '.join(cls.abilities)}")

# Rogue Class
class Rogue:
    name = "Rogue"
    description = ("Rogues rely on cunning, stealth, and their foes’ vulnerabilities to get the \n"
                   "upper hand in any situation. They have a knack for finding the solution to just \n"
                   "about any problem. A few even learn magical tricks to supplement their other \n"
                   "abilities. Many Rogues focus on stealth and deception, while others refine skills \n"
                   "that help them in a dungeon environment, such as climbing, finding and \n"
                   "disarming traps, and opening locks.\n")
    proficiency_bonus = 2
    starting_hp = 10
    starting_equipment = ["Shortsword", "Dagger", "Shortbow", "Dark Leather Armor"]
    starting_gold = 25
    abilities = ["Sneak Attack: You know how to strike subtly and exploit a foe’s distraction. \n"
                 "Once per turn, you can deal an extra 1d6 damage to one creature you hit with \n"
                 "an attack roll if you have Advantage on the roll and the attack uses a Finesse \n"
                 "or a Ranged weapon. The extra damage’s type is the same as the weapon’s type.\n "]

    @classmethod
    def display_info(cls):
        print(f"{cls.name}: {cls.description}")
        print(f"Proficiency Bonus: {cls.proficiency_bonus}")
        print(f"Abilities: {', '.join(cls.abilities)}")

# Monk Class
class Monk:
    name = "Monk"
    description = ("Monks use rigorous combat training and mental discipline to align themselves \n"
                   "with the multiverse and focus their internal reservoirs of power. Different Monks \n"
                   "conceptualize this power in various ways: as breath, energy, life force, essence, \n"
                   "or self, for example. Whether channeled as a striking display of martial prowess or \n"
                   "as a subtler manifestation of defense and speed, this power infuses all that a Monk does.\n")
    proficiency_bonus = 2
    starting_hp = 10
    starting_equipment = ["Quarterstaff", "Shortbow", "Monks Robes"]
    starting_gold = 25
    abilities = ["Unarmored Defense: While you aren’t wearing armor or wielding a Shield, your base Armor Class \n"
                 "equals 10 plus your Dexterity and Wisdom modifiers.\n"]

    @classmethod
    def display_info(cls):
        print(f"{cls.name}: {cls.description}")
        print(f"Proficiency Bonus: {cls.proficiency_bonus}")
        print(f"Abilities: {', '.join(cls.abilities)}")

all_classes = {
    "Fighter": Fighter,
    "Paladin": Paladin,
    "Rogue": Rogue,
    "Monk": Monk
}