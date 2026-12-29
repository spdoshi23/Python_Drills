class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
    def attack(self):
        print(f"{self.name} attacks")
        print(f"Attack Power: {self.attack_power}")
    def take_damage(self, damage):
        self.health = self.health - damage
    def is_alive(self):
        if self.health > 0:
            return True
        else:
            return False

class Boss(Character):
    def __init__(self, name, health, attack_power, rage_multiplier):
        super().__init__(name, health, attack_power)
        self.rage_multiplier = rage_multiplier
    def attack(self):
        print(f"{self.name} attacks")
        damage = self.attack_power * self.rage_multiplier
        print(f"Damage dealt: {damage}")
    def enrage(self):
        self.rage_multiplier = self.rage_multiplier + 0.5


boss = Boss("Dragon", 1000, 50, 2)

boss.attack()
boss.take_damage(150)
boss.enrage()
boss.attack()

print(boss.health)
print(boss.is_alive())
print(boss.rage_multiplier)









