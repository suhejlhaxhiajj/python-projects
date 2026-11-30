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
