import races
import classes

class PlayerCharacter:
    def __init__(self):
        self.stats = {
            "Strength": 8,
            "Dexterity": 8,
            "Constitution": 8,
            "Intelligence": 8,
            "Wisdom": 8,
            "Charisma": 8
        }
        self.race = None
        self.play_class = None

    def apply_race_bonuses(self, race):
        print(f"Applying racial bonuses for {race.name}: {race.stat_bonuses}")

        for stat, bonus in race.stat_bonuses.items():
            self.stats[stat] += bonus

        print(f"Current Player Attributes: {self.stats}")