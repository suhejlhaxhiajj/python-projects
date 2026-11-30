
#@TODO use brakes in Wheels
class Wheel:
    MIN_SPEED: int = 0
    MAX_SPEED: int = 500
    ALLOWED_THROTTLES: set = {"D", "R", "N"}
    pressure: float
    throttle : str
    name : str
    speed : float

    def __init__(self, name: str):
        print('Called "Wheel.__init__" Method')
        self.throttle = "N"  # D - Forward / R - Backward / N - Neutral
        self.speed = 0
        self.name = name
        print("Just created a basic Wheel with the default data and the input characteristics")
        print(self)

    def go_forward(self):
        print('Called "Wheel.go_forward" Method')
        if not self.is_directed_forward():
            self.throttle = "D"
            print(f'Wheel "{self.name}" just directed forward')
            print(self)
            return True
        else:
            print(f'ALARM: The Wheels are in "{self.throttle}" mode')
            print(self)
            return False

    def set_neutral(self):
        print('Called "Wheel.set_neutral" Method')
        if not self.is_neutral():
            self.throttle = "N"
            print(f'Wheel "{self.name}" just directed Neutral')
            print(self)
            return True
        else:
            print(f'ALARM: The Wheels are in "{self.throttle}" mode')
            print(self)
            return False

    def go_backward(self):
        print('Called "Wheel.go_backward" Method')
        if not self.is_directed_backward():
            self.throttle = "R"
            print(f'Wheel "{self.name}" just directed Backward')
            print(self)
            return True
        else:
            print(f'ALARM: The Wheel is in "{self.throttle}" mode')
            print(self)
            return False

    def is_directed_forward(self):
        print('Called "Wheel.is_directed_forward" Method')
        if self.throttle == "D":
            print("Wheel is directed Forward")
            return True
        else:
            print("Wheel is not directed Forward")
            return False

    def is_directed_backward(self):
        print('Called "Wheel.is_directed_backward" Method')
        if self.throttle == "R":
            print("Wheel is directed Backward")
            return True
        else:
            print("Wheel is not directed Backward")
            return False

    def is_neutral(self):
        print('Called "Wheel.is_neutral" Method')
        if self.throttle == "N":
            print("Wheel is Neutral")
            return True
        else:
            print("Wheel is not Neutral")
            return False

    def speed_up(self, percentage_level):
        print('Called "Wheel.speed_up" Method')
        speed = self.percentage_to_value(percentage_level)
        if self.speed + speed <= self.MAX_SPEED:
            self.speed += speed
        else:
            self.speed = self.MAX_SPEED
        print(self)

    def speed_down(self, percentage_level):
        print('Called "Wheel.speed_down" Method')
        speed = self.percentage_to_value(percentage_level)
        if self.speed - speed >= self.MIN_SPEED:
            self.speed -= speed
        else:
            self.speed = self.MIN_SPEED
        print(self)

    def percentage_to_value(self, percentage_level):
        print('Called "Wheel.percentage_to_value" Method')
        speed = self.MAX_SPEED * percentage_level / 100
        return speed

    def __str__(self):
        return f'name: "{self.name}" | throttle: {self.throttle} | speed: {self.speed}'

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

class RearWheel (Wheel):
    def __init__(self, name: str):
        print('Called "WheelBackward.__init__" Method')
        super().__init__(name)
        print(f'Just created Backward Wheel with name: "{name}"')

    def speed_up(self, level):
        print('Called "RearWheel.speed_up" Method')
        if self.speed + level <= self.MAX_SPEED:
            self.speed += level
        else:
            self.speed = self.MAX_SPEED
        print(self)

class Differential:
    MAX_LEFT: int = -45
    MAX_RIGHT: int = 45
    name: str
    steer: int

    front_wheel_left: FrontWheel
    front_wheel_right: FrontWheel

    def __init__(self, front_wheel_left, front_wheel_right):
        print('Called "FrontWheelsDifferential.__init__" Method')

        self.wheel_forward_left = front_wheel_left
        self.wheel_forward_right = front_wheel_right
        print(self)

    def turn_left(self, degree: int):
        print('Called "FrontWheelsDifferential.turn_left" Method')
        self.wheel_forward_left.turn_left(degree)
        self.wheel_forward_right.turn_left(degree)

    def turn_right(self, degree: int):
        print('Called "FrontWheelsDifferential.turn_right" Method')
        self.wheel_forward_left.turn_right(degree)
        self.wheel_forward_right.turn_right(degree)

    def __str__(self):
        print('Called "FrontWheelsDifferential.__str__" Method')
        return f'Differential: [WheelsForward: [Left: "{self.wheel_forward_left}"] | Right: [{self.wheel_forward_right}]'

class Transmission:
    ALLOWED_THROTTLES: set = {"D", "R", "N"}
    MIN_SPEED: int = 0
    MAX_SPEED: int = 500
    throttle: str
    speed: float
    rear_wheel_left: RearWheel
    rear_wheel_right: RearWheel


    def __init__(self, rear_wheel_left, rear_wheel_right):
        print('Called "Transmission.__init__" Method')
        self.speed = 0
        self.throttle = "N"
        self.rear_wheel_left = rear_wheel_left
        self.rear_wheel_right = rear_wheel_right
        print(self)

    def speed_up(self, percentage_level):
        print('Called "Transmission.speed_up" Method')
        #@TODO check speed to do not pass the limitations
        speed_level = self.percentage_to_speed(percentage_level)
        self.speed += speed_level
        self.rear_wheel_left.speed_up(self.speed)
        self.rear_wheel_right.speed_up(self.speed)
        print(self)

    def speed_down(self, percentage_level):
        print('Called "Transmission.speed_down" Method')
        speed_level = self.percentage_to_speed(percentage_level)
        self.speed -= speed_level
        self.rear_wheel_left.speed_down(percentage_level)
        self.rear_wheel_right.speed_down(percentage_level)
        print(self)

    def stop(self):
        self.speed = self.MIN_SPEED
        #@TODO activate brakes of the wheel

    def go_forward(self):
        print('Called "Transmission.go_forward" Method')
        self.throttle = "D"
        self.rear_wheel_left.go_forward()
        self.rear_wheel_right.go_forward()
        print(self)

    def set_neutral(self):
        print('Called "Transmission.set_neutral" Method')
        self.throttle = "N"
        self.rear_wheel_left.set_neutral()
        self.rear_wheel_right.set_neutral()
        print(self)

    def go_backward(self):
        print('Called "Transmission.go_backward" Method')
        self.throttle = "R"
        self.rear_wheel_left.go_backward()
        self.rear_wheel_right.go_backward()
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
        return f'Transmission: throttle {self.throttle} | speed: {self.speed} [Left: "{self.rear_wheel_left}" | Right: {self.rear_wheel_right}]'

