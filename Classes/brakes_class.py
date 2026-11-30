# from VehicleFactory.Classes.control_system_class import ControlSystem
from VehicleFactory.Classes.wheel_class import Wheel

class Brakes:
    PRESS_MIN_LEVEL: int = 0
    PRESS_LEVEL_MAX: int = 100
    press_level: float

    def __init__(self):
        print('Called "Brakes.__init__" Method')
        self.press_level = 0
        print(f"Just created new basic brakes with the default data and the input characteristics")
        print(self)

    def __str__(self):
        print('Called "Brakes.__str__" Method')
        return f"Brake Status: {self.press_level}/{self.PRESS_LEVEL_MAX}"

    def activate(self, level):
        print('Called "Brakes.activate" Method')
        if self.press_level + level <= self.PRESS_LEVEL_MAX:
            self.press_level += level
        else:
            self.press_level = self.PRESS_LEVEL_MAX
        print(self)

    def deactivate(self, level):
        print('Called "Brakes.deactivate" Method')
        if self.press_level - level > self.PRESS_MIN_LEVEL:
            self.press_level -= level
        else:
            self.press_level = self.PRESS_MIN_LEVEL
        print(self)

    def is_activated(self):
        print('Called "Brakes.is_activated" Method')
        if self.press_level > self.PRESS_MIN_LEVEL:
            return True
        else:
            return False

class BrakePads(Brakes):
    wheel: Wheel
    name: str

    def __init__(self, name, wheel: Wheel):
        print('Called "BrakePads.__init__" Method')
        self.name = name
        self.wheel = wheel
        super().__init__()
        print(f'Just created new "Wheel-Brakes" with the default data and the input characteristics')
        print(self)

    def activate(self, level):
        print('Called "BrakePads.activate" Method')
        self.press_level = level
        self.wheel.speed_down(level)
        print(self)

    def deactivate(self, level):
        print('Called "BrakePads.deactivate" Method')
        self.press_level = level
        self.wheel.speed_up(level)
        print(self)

    def __str__(self):
        print('Called "BrakePads.__str__" Method')
        return f"BrakePads: name: {self.name} | Status: {self.press_level}/{self.PRESS_LEVEL_MAX} | wheel:[ {self.wheel}]"

class FootBrakes(Brakes):
    # control_system: ControlSystem

    def __init__(self): #control_system: ControlSystem
        print('Called "FootBrakes.__init__" Method')
        # self.control_system = control_system
        super().__init__()
        print(f'Just created new "Foot-Brakes" with the default data and the input characteristics')
        print(self)

    def press(self, press_level : float):
        print('Called "FootBrakes.press" Method')
        press_level_calculated = self.PRESS_LEVEL_MAX * (press_level / 100)
        self.press_level = min(self.press_level + press_level_calculated, self.PRESS_LEVEL_MAX)
        print(f"Foot-Brakes just activated with {press_level} %") #@TODO if the max is reached, the press level could be less than requested.
        # self.wheelBrakes.activate(press_level)
        # self.control_system.wheelsBackward.
        print(self)

    def release (self, press_level : float):
        print('Called "FootBrakes.release" Method')
        press_level_calculated = self.PRESS_LEVEL_MAX * (press_level / 100)
        self.press_level = max(self.press_level - press_level_calculated, 0)
        print(f"Foot-Brakes just activated with {press_level} %")
        print(self)

    def are_pressed (self):
        print('Called "FootBrakes.are_pressed" Method')
        if self.press_level > 0:
            print("Foot-Brakes are pressed")
            print(self)
            return True
        else:
            print("Foot-Brakes are not pressed")
            print(self)
            return False

    def __str__(self):
        print('Called "FootBrakes.__str__" Method')
        return f"FootBrakes Status: {self.press_level}/{self.PRESS_LEVEL_MAX}"

class HandBrakes (Brakes):

    def __init__(self):
        print('Called "HandBrakes.__init__" Method')
        super().__init__()
        print(f'Just created new "HandBrakes" with the default data and the input characteristics')
        print(self)

    def activate(self):
        print('Called "HandBrakes.activate" Method')
        if self.press_level == self.PRESS_LEVEL_MAX:
            print("ALARM: Hand-Brakes are currently activated!")
            print(self)
            return False

        self.press_level = self.PRESS_LEVEL_MAX
        print("Hand-Brakes just activated!")
        print(self)
        return True

    def deactivate(self):
        print('Called "HandBrakes.deactivate" Method')
        if self.press_level > 0:
            self.press_level = 0
            print("Hand-Brakes just deactivated!")
            print(self)
            return True
        else:
            print("ALARM: Hand-Brakes are currently deactivated!")
            print(self)
            return False

    def are_activated(self):
        print('Called "HandBrakes.are_activated" Method')
        if self.press_level > 0:
            print("Hand-Brakes are activated")
            print(self)
            return True
        else:
            print("Hand-Brakes are not activated")
            print(self)
            return False
    def __str__(self):
        return f"HandBrakes Status: {self.press_level}/{self.PRESS_LEVEL_MAX}"

