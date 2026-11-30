from VehicleFactory.Classes.Components.tank_class import Tank
from VehicleFactory.Classes.Components.engine_class import Engine
from VehicleFactory.Classes.SystemClasses.steering_system import SteeringSystem
from VehicleFactory.Classes.WheelClasses.front_wheel import FrontWheel
from VehicleFactory.Classes.WheelClasses.rear_wheel import RearWheel

##################################################################


fwl = FrontWheel("FrontWheel-Left")
fwr = FrontWheel("FrontWheel-Right")
rwl = RearWheel("RearWheel-Left")
rwr = RearWheel("RearWheel-Right")

front_wheels = [fwl, fwr]
rear_wheels = [rwl, rwr]

tank : Tank = Tank(fuel_type="DIESEL")
steeringSystem = SteeringSystem(front_wheels, rear_wheels)

engine1 : Engine

try:
    engine1 = Engine(power=250, fuel_type="PETROL", tank=tank, steering_system=steeringSystem)
except ValueError as e:
    print(f"ERROR: Engine1 Was not created! Reason: {e}")


engine2 : Engine = Engine(power=250, fuel_type="DIESEL", tank=tank, steering_system=steeringSystem)

print(engine2.is_on())

engine2.start()

tank.fill(50)

engine2.start()

engine2.speed_up(10)

engine2.stop()