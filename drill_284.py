class Player:
    def __init__(self, name):
        self.name = name
    def show_player(self):
        print(f"{self.name}")

class Warrior:
    def __init__(self, weapon):
        self.weapon = weapon
    def attack(self):
        print(f"Attacking with {self.weapon}")

class MagicUser:
    def __init__(self, spell):
        self.spell = spell
    def cast_spell(self):
        print(f"Casting {self.spell}")

class HybridCharacter(Player, Warrior, MagicUser):
    def __init__(self, name, weapon, spell):
        Player.__init__(self, name)
        Warrior.__init__(self, weapon)
        MagicUser.__init__(self, spell)

hero = HybridCharacter("Aragon", "Sword", "Fireball")

hero.show_player()
hero.attack()
hero.cast_spell()





