from VehicleFactory.Classes.WheelClasses.front_wheel import FrontWheel

class Differential:
    MAX_LEFT: int = -45
    MAX_RIGHT: int = 45
    name: str
    steer: int

    front_wheel_left: FrontWheel
    front_wheel_right: FrontWheel

    def __init__(self, front_wheels: list[FrontWheel]):
        print('Called "FrontWheelsDifferential.__init__" Method')

        self.front_wheel_left = front_wheels[0]
        self.front_wheel_right = front_wheels[1]
        print(self)

    def turn_left(self, degree: int):
        print('Called "FrontWheelsDifferential.turn_left" Method')
        self.front_wheel_left.turn_left(degree)
        self.front_wheel_right.turn_left(degree)

    def turn_right(self, degree: int):
        print('Called "FrontWheelsDifferential.turn_right" Method')
        self.front_wheel_left.turn_right(degree)
        self.front_wheel_right.turn_right(degree)

    def __str__(self):
        print('Called "FrontWheelsDifferential.__str__" Method')
        return f'Differential: [WheelsForward: [Left: "{self.front_wheel_left}"] | Right: [{self.front_wheel_right}]'