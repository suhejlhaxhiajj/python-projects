from VehicleFactory.Classes.WheelClasses.wheel import Wheel

class FrontWheel(Wheel):
    MAX_LEFT: int = -45
    MAX_RIGHT: int = 45
    name : str
    steer : int

    def __init__(self, name: str):
        print('Called "FrontWheel.__init__" Method')
        self.steer = 0  # From 0 to 45 -> Right | From 0 to -45 -> Left
        super().__init__(name)
        print(f'Just created Forward Wheel with name: "{name}"')
        print(self)

    def turn_left(self, degree: int):
        print('Called "FrontWheel.turn_left" Method')
        old_steer = self.steer
        if (self.steer - degree) > self.MAX_LEFT:
            self.steer -= degree
            print(f"{self.name} just turned left with -{degree} degrees, from {old_steer} to {self.steer} degrees.")
            print(self)
            return True
        else:
            self.steer = self.MAX_LEFT
            print(f"ALARM: Wheel Reached MAX LEFT TURN {self.MAX_LEFT}")
            print(self)
            return False
        # self.steer = max(self.steer - degree, self.MAX_LEFT)


    def turn_right(self, degree: int):
        print('Called "FrontWheel.turn_right" Method')
        old_steer = self.steer
        self.steer = min(self.steer + degree, self.MAX_RIGHT)
        if self.steer < self.MAX_RIGHT:
            print(f"{self.name} just turned right with +{degree} degrees from {old_steer} to {self.steer} degrees.")
            print(self)
            return True
        else:
            print(f"ALARM: Wheel Reached MAX RIGHT TURN {self.MAX_RIGHT}")
            print(self)
            return False


    def __str__(self):
        print('Called "FrontWheel.__str__" Method')
        return f'Wheel Forward Status: name: "{self.name}" | throttle: {self.throttle} | steer: {self.steer} | MAX_LEFT: {self.MAX_LEFT} | MAX_RIGHT: {self.MAX_RIGHT} | speed: {self.speed}'
