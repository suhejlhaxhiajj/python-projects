from VehicleFactory.Classes.WheelClasses.wheel import Wheel

class RearWheel (Wheel):
    def __init__(self, name: str):
        print('Called "WheelBackward.__init__" Method')
        super().__init__(name)
        print(f'Just created Backward Wheel with name: "{name}"')
