from VehicleFactory.Classes.BrakeClasses.brakes import Brakes
from VehicleFactory.Classes.SystemClasses.steering_system import SteeringSystem

class HandBrakes (Brakes):

    def __init__(self, steering_system: SteeringSystem):
        print('Called "HandBrakes.__init__" Method')
        self.steering_system = steering_system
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
        self.steering_system.brake_press(100)
        print("Hand-Brakes just activated!")
        print(self)
        return True

    def deactivate(self):
        print('Called "HandBrakes.deactivate" Method')
        if self.press_level == 0:
            print("ALARM: Hand-Brakes are currently deactivated!")
            print(self)
            return False
        else:
            self.press_level = 0
            self.steering_system.brake_release()
            print("Hand-Brakes just deactivated!")
            print(self)
            return True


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