class Wheel:
    MIN_SPEED: int = 0
    MAX_SPEED: int = 500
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
