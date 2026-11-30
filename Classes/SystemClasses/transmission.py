from VehicleFactory.Classes.WheelClasses.rear_wheel import RearWheel
from VehicleFactory.Classes.BrakeClasses.brake_pads import BrakePads

class Transmission:
    ALLOWED_THROTTLES: set = {"D", "R", "N"}
    MIN_SPEED: int = 0
    MAX_SPEED: int = 500


    def __init__(self, rear_wheels: list[RearWheel]):
        print('Called "Transmission.__init__" Method')
        self.speed: float = 0
        self.throttle: str = "N"
        self.rear_wheels = rear_wheels
        self.brakePads = [BrakePads(f"BrakePad-Rare-Left", self.rear_wheels[0]),
                          BrakePads(f"BrakePad-Rare-Right", self.rear_wheels[1])]
        print(self)

    def speed_up(self, percentage_level):
        print('Called "Transmission.speed_up" Method')
        speed_level = self.percentage_to_speed(percentage_level)
        self.speed += speed_level
        for rear_wheel in self.rear_wheels:
            rear_wheel.speed_up(self.speed)
        print(self)

    def speed_down(self, percentage_level):
        print('Called "Transmission.speed_down" Method')
        for brake_pad in self.brakePads:
            brake_pad.activate(percentage_level)
        print(self)

    def stop(self):
        self.speed = self.MIN_SPEED
        for brake_pad in self.brakePads:
            brake_pad.activate(100) #100%

    def go_forward(self):
        print('Called "Transmission.go_forward" Method')
        self.throttle = "D"
        for rear_wheel in self.rear_wheels:
            rear_wheel.go_forward()
        print(self)

    def set_neutral(self):
        print('Called "Transmission.set_neutral" Method')
        self.throttle = "N"
        for rear_wheel in self.rear_wheels:
            rear_wheel.set_neutral()
        print(self)

    def go_backward(self):
        print('Called "Transmission.go_backward" Method')
        self.throttle = "R"
        for rear_wheel in self.rear_wheels:
            rear_wheel.go_backward()
        print(self)

    def are_directed_forward(self):
        print('Called "Transmission.are_directed_forward" Method')
        if self.throttle == "D":
            return True
        else:
            return False
        # if self.rear_wheel_left.is_directed_forward() and self.rear_wheel_right.is_directed_forward():
        #     return True
        # else:
        #     return False

    def are_directed_backward(self):
        print('Called "Transmission.are_directed_backward" Method')
        if self.throttle == "R":
            return True
        else:
            return False
        # if self.rear_wheel_left.is_directed_backward() and self.rear_wheel_right.is_directed_backward():
        #     return True
        # else:
        #     return False

    def are_neutral(self):
        print('Called "Transmission.are_neutral" Method')
        if self.throttle == "N":
            return True
        else:
            return False
        # if self.rear_wheel_left.is_neutral() and self.rear_wheel_right.is_neutral():
        #     return True
        # else:
        #     return False

    def percentage_to_speed(self, percentage_level):
        print('Called "Wheel.percentage_to_speed" Method')
        speed_level = self.MAX_SPEED * percentage_level / 100
        return speed_level

    def __str__(self):
        print('Called "Transmission.__str__" Method')
        return (
                f'Transmission: throttle {self.throttle} | speed: {self.speed}\n'
                f'Rear Wheels: "{', '.join(str(rear_wheel) for rear_wheel in self.rear_wheels)}\n'
                f"  Brake Pads: {', '.join(str(brake) for brake in self.brakePads)}"
        )
