from VehicleFactory.Classes.SystemClasses.transmission import Transmission
from VehicleFactory.Classes.SystemClasses.differential import Differential

class SteeringSystem:
    def __init__(self, front_wheels, rear_wheels):
        print('Called "SteeringSystem.__init__" Method')

        self.differential = Differential(front_wheels)
        self.transmission = Transmission(rear_wheels)

        print(self)

    def turn_left(self, degree: int):
        print('Called "SteeringSystem.turn_left" Method')
        self.differential.turn_left(degree)
        self.transmission.go_forward()  # Ensure car is moving forward when turning
        print(f"Turning left by {degree} degrees.")
        print(self)

    def turn_right(self, degree: int):
        print('Called "SteeringSystem.turn_right" Method')
        self.differential.turn_right(degree)
        self.transmission.go_forward()  # Ensure car is moving forward when turning
        print(f"Turning right by {degree} degrees.")
        print(self)

    def move_forward(self):
        print('Called "SteeringSystem.move_forward" Method')
        self.transmission.go_forward()  # Moving the car forward
        print(self)

    def move_backward(self):
        print('Called "SteeringSystem.move_backward" Method')
        self.transmission.go_backward()  # Moving the car backward
        print("Moving backward.")
        print(self)

    def brake_press(self, level):
        print('Called "SteeringSystem.brake_press" Method')
        self.transmission.speed_down(level)
        print(self)

    def brake_release(self, level):
        print('Called "SteeringSystem.brake_release" Method')
        self.transmission.speed_up(level)
        print(self)

    def __str__(self):
        return (
            f"SteeringSystem:\n"
            f"  Transmission: {self.transmission}\n"
            f"  Differential: {self.differential}"
        )
