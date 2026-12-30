class Character:
  def __init__(self,name,health,attack,blood):
    self.name=name
    self.health=health
    self.attack=attack
    self.blood=blood

  def attack_enemy(self):
    print(f'{self.name} attacks with power {self.attack}')

warrior = Character('THor',100,50,'red')
mage=Character('Gandalf',80,70,'black')

warrior.attack_enemy()
mage.attack_enemy()