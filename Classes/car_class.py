from VehicleFactory.Classes.Components.tank_class import Tank
from VehicleFactory.Classes.Components.engine_class import Engine
from VehicleFactory.Classes.SystemClasses.control_system import ControlSystem
from VehicleFactory.Classes.SystemClasses.steering_system import SteeringSystem
from VehicleFactory.Classes.WheelClasses.front_wheel import FrontWheel
from VehicleFactory.Classes.WheelClasses.rear_wheel import RearWheel

class Car:

    def __init__(self, seats: int, model: str, fuel_type: str, engine_power: int):
        print('Called "Car.__init__" Method')

        self.seats = seats
        self.model = model

        # Initialize all the components of the car
        self.tank = Tank(fuel_type)

        self.front_wheels = [FrontWheel("Front-Left"), FrontWheel("Front-Right")]
        self.rear_wheels = [RearWheel("Rear-Left"), RearWheel("Rear-Right")]
        self.steering_system = SteeringSystem(self.front_wheels, self.rear_wheels)
        self.engine = Engine(engine_power, fuel_type, self.tank, self.steering_system)

        #komandimi i makines do te behet nepermjet ControlSystem
        self.control_system = ControlSystem(self.engine, self.steering_system)

        print("Car initialized with all components.")
        print(self)

    def fill(self, fuel_level: int):
        print('Called "Car.fill" Method')
        self.tank.fill(fuel_level)
        print("Car just Filled")
        print(self)

    def __str__(self):
        print('Called "Car.__str__" Method')
        return f"Model: {self.model}, Seats: {self.seats}, Tank: {self.tank}, Engine: {self.engine}, Control System: {self.control_system}"
