from abc import ABC, abstractmethod

#Abstract Base Class
class Hero(ABC):
    def __init__(self, name, health, power, level):
        self.name = name
        self.health = health
        self._power = power
        self._level = level

    @abstractmethod
    def info(self):
        pass

    @property
    def power(self):
        return self._power

    @power.setter
    def power(self, value):
        self._power += value
        self.on_power_change(self._power)
        

    @power.getter
    def power(self):
        return self._power 

    @abstractmethod
    def on_power_change(self, value):
        pass

#Sub Class
class Hero_jungler(Hero):
    def __init__(self,name, power, level):
        super().__init__(name, 100, power, level)
       
    def on_power_change(self, value):
        new_level = (value//100)+1

        if new_level > self._level:
            self._level = new_level
            print(f"{self.name} Level Up to {self._level}")

    def info(self):
        print(f"{self.name}\n\tHealth : {self.health}\n\tPower  : {self._power}\n\tLevel  : {self._level}")

class Hero_goldlaner(Hero):
    def __init__(self,name, power, level):
        super().__init__(name, 99, power, level)
       
    def on_power_change(self, value):
        new_level = (value//100)+1

        if new_level > self._level:
            self._level = new_level
            print(f"{self.name} Level Up to {self._level}")

    def info(self):
        print(f"{self.name}\n\tHealth : {self.health}\n\tPower  : {self._power}\n\tLevel  : {self._level}")

class Hero_midlaner(Hero):
    def __init__(self,name, power, level):
        super().__init__(name, 95, power, level)
       
    def on_power_change(self, value):
        new_level = (value//100)+1

        if new_level > self._level:
            self._level = new_level
            print(f"{self.name} Level Up to {self._level}")

    def info(self):
        print(f"{self.name}\n\tHealth : {self.health}\n\tPower  : {self._power}\n\tLevel  : {self._level}")

class Hero_explaner(Hero):
    def __init__(self,name, power, level):
        super().__init__(name, 105, power, level)
       
    def on_power_change(self, value):
        new_level = (value//100)+1

        if new_level > self._level:
            self._level = new_level
            print(f"{self.name} Level Up to {self._level}")

    def info(self):
        print(f"{self.name}\n\tHealth : {self.health}\n\tPower  : {self._power}\n\tLevel  : {self._level}")

class Hero_roamer(Hero):
    def __init__(self,name, power, level):
        super().__init__(name, 115, power, level)
       
    def on_power_change(self, value):
        new_level = (value//100)+1

        if new_level > self._level:
            self._level = new_level
            print(f"{self.name} Level Up to {self._level}")


    def info(self):
        print(f"{self.name}\n\tHealth : {self.health}\n\tPower  : {self._power}\n\tLevel  : {self._level}")
