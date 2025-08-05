# Standard Human Race
class Human:
    name = "Human"
    description = ("In the reckonings of most worlds, humans are the youngest of the \n"
                   "common races, late to arrive on the world scene and short-lived \n"
                   "in comparison to dwarves, elves, and dragons. Perhaps it is because \n"
                   "of their shorter lives that they strive to achieve as much as they \n"
                   "can in the years they are given. Or maybe they feel they have something \n"
                   "to prove to the elder races, and that’s why they build their mighty \n"
                   "empires on the foundation of conquest and trade. Whatever drives them, \n"
                   "humans are the innovators, the achievers, and the pioneers of the worlds.\n")
    stat_bonuses = {"Strength": 1,
                    "Dexterity": 1,
                    "Constitution": 1,
                    "Intelligence": 1,
                    "Wisdom": 1,
                    "Charisma": 1}
    size = "Medium"
    speed = 30
    racial_traits = ["Adaptability: +1 to all stats."]

    @classmethod
    def display_info(cls):
        print(f"{cls.name}: {cls.description}")
        print(f"Stat Bonuses: {cls.stat_bonuses}")
        print(f"Racial Traits: {', '.join(cls.racial_traits)}")

# Standard Elf Race
class Elf:
    name = "Elf"
    description = ("Elves are graceful and wise, with keen senses and a deep connection to nature and magic. \n"
                   "They tend to live long lives and are often aloof, focused on the bigger picture.\n")
    stat_bonuses = {"Dexterity": 2,
                    "Intelligence": 1}
    size = "Medium"
    speed = 30
    racial_traits = ["Darkvision: See in darkness up to 30ft\n",
                     "Fey Ancestry: Advantage on saving throws against being charmed.\n"]

    @classmethod
    def display_info(cls):
        print(f"{cls.name}: {cls.description}")
        print(f"Stat Bonuses: {cls.stat_bonuses}")
        print(f"Racial Traits: {', '.join(cls.racial_traits)}")

# Standard Half-Orc Race
class HalfOrc:
    name = "Half-Orc"
    description = ("Whether united under the leadership of a mighty warlock or having fought to a \n"
                   "standstill after years of conflict, orc and human communities, sometimes form \n"
                   "alliances. When these alliances are sealed by marriages, half-orcs are born. \n"
                   "Some half-orcs rise to become proud leaders of orc communities. Some venture \n"
                   "into the world to prove their worth. Many of these become adventurers, achieving \n"
                   "greatness for their mighty deeds.")
    stat_bonuses = {"Strength": 2,
                    "Constitution": 1}
    size = "Medium"
    speed = 30
    racial_traits = ["Darkvision: See in darkness up to 30ft",
                     "Savage Attacks: When you score a critical hit with a melee weapon attack, \n"
                     "you can roll one of the weapon’s damage dice one additional time and add \n"
                     "it to the extra damage of the critical hit.\n"]

    @classmethod
    def display_info(cls):
        print(f"{cls.name}: {cls.description}")
        print(f"Stat Bonuses: {cls.stat_bonuses}")
        print(f"Racial Traits: {', '.join(cls.racial_traits)}")

# Standard Dwarf Race
class Dwarf:
    name = "Dwarf"
    description = ("Kingdoms rich in ancient grandeur, halls carved into the roots of mountains, \n"
                   "the echoing of picks and hammers in deep mines and blazing forges, a commitment \n"
                   "to clan and tradition, and a burning hatred of goblins and orcs—these common \n"
                   "threads unite all dwarves.\n")
    stat_bonuses = {"Constitution": 2}
    size = "Medium"
    speed = 25
    racial_traits = ["Darkvision: See in darkness up to 30ft",
                     "Dwarven Resilience: You have advantage on saving throws against poison, and \n"
                     "you have resistance against poison damage (explained in the “Combat” section).\n"]

    @classmethod
    def display_info(cls):
        print(f"{cls.name}: {cls.description}")
        print(f"Stat Bonuses: {cls.stat_bonuses}")
        print(f"Racial Traits: {', '.join(cls.racial_traits)}")


all_races = {
    "Human": Human,
    "Elf": Elf,
    "Half-Orc": HalfOrc,
    "Dwarf": Dwarf
}
