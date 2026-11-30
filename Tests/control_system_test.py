from VehicleFactory.Classes.BrakeClasses.brakes import Brakes
from VehicleFactory.Classes.WheelClasses.front_wheel import FrontWheel
from VehicleFactory.Classes.WheelClasses.rear_wheel import RearWheel
from VehicleFactory.Classes.BrakeClasses.brake_pads import BrakePads

from VehicleFactory.Classes.SystemClasses.transmission import Transmission
from VehicleFactory.Classes.SystemClasses.differential import Differential
##################################################################


fwl = FrontWheel("FrontWheel-Left")
f1 = BrakePads("Ferrota-Para-Majtas", fwl)

fwr = FrontWheel("FrontWheel-Right")
f2 = BrakePads("Ferrota-Para-Djathtas", fwr)

rwl = RearWheel("RearWheel-Left")
f3 = BrakePads("Ferrota-Mbrapa-Majtas", rwl)

rwr = RearWheel("RearWheel-Right")
f4 = BrakePads("Ferrota-Mbrapa-Djathtas", rwr)

front_wheels = [fwl, fwr]
rear_wheels = [rwl, rwr]

print("TESTING TRANSMISSIONSSSSSSSSSSSSSSSSSSSSSSSSSSSSs")
d = Differential(front_wheels)
d.turn_left(10)
d.turn_left(10)
d.turn_left(10)
d.turn_left(10)
d.turn_left(10)

d.turn_right(10)
d.turn_right(10)
d.turn_right(10)
d.turn_right(10)
d.turn_right(10)
d.turn_right(10)
d.turn_right(10)
d.turn_right(10)
d.turn_right(10)


print("TESTING TRANSMISSIONSSSSSSSSSSSSSSSSSSSSSSSSSSSS speed_up")
t = Transmission(rear_wheels)
t.speed_up(10)
t.speed_up(10)
t.speed_up(10)
t.speed_up(10)
t.speed_up(10)
t.speed_up(10)
t.speed_up(10)
t.speed_up(10)
t.speed_up(10)
t.speed_up(10)

print("TESTING TRANSMISSIONSSSSSSSSSSSSSSSSSSSSSSSSSSSS speed_down")
t.speed_down(50)
t.speed_down(50)

