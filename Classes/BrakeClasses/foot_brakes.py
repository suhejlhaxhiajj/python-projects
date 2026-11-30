from VehicleFactory.Classes.BrakeClasses.brakes import Brakes
from VehicleFactory.Classes.SystemClasses.steering_system import SteeringSystem

class FootBrakes(Brakes):
    steering_system: SteeringSystem

    def __init__(self, steering_system: SteeringSystem): #control_system: ControlSystem
        print('Called "FootBrakes.__init__" Method')
        self.steering_system = steering_system
        super().__init__()
        print(f'Just created new "Foot-Brakes" with the default data and the input characteristics')
        print(self)

    def press(self, press_level : float):
        print('Called "FootBrakes.press" Method')
        press_level_calculated = self.PRESS_LEVEL_MAX * (press_level / 100)
        self.press_level = min(self.press_level + press_level_calculated, self.PRESS_LEVEL_MAX)
        print(f"Foot-Brakes just activated with {press_level} %") #@TODO if the max is reached, the press level could be less than requested.
        self.steering_system.brake_press(press_level)
        print(self)

    def release (self, press_level : float):
        print('Called "FootBrakes.release" Method')
        press_level_calculated = self.PRESS_LEVEL_MAX * (press_level / 100)
        self.press_level = max(self.press_level - press_level_calculated, 0)
        print(f"Foot-Brakes just activated with {press_level} %")
        self.steering_system.brake_release(press_level)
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
    #@TODO print steering_system too
