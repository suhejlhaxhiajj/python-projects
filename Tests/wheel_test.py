from VehicleFactory.Classes.BrakeClasses.brakes import Brakes
from VehicleFactory.Classes.WheelClasses.wheel import Wheel
from VehicleFactory.Classes.WheelClasses.front_wheel import FrontWheel
from VehicleFactory.Classes.WheelClasses.rear_wheel import RearWheel
from VehicleFactory.Classes.BrakeClasses.brake_pads import BrakePads


w1 = Wheel("rrote Bazike")

w2 = Wheel("micheline")
w3 = Wheel("komerdasre")
w4 = Wheel("rrote bazike")


fwr = FrontWheel("FrontWheel-Right")
fwl = FrontWheel("FrontWheel-Left")
rwl = RearWheel("RearWheel-Left")
rwr = RearWheel("RearWheel-Right")

fwl.turn_left(10)
fwl.turn_left(10)
fwl.turn_left(10)
fwl.turn_left(10)
fwl.turn_left(10)
fwl.turn_left(10)

fwl.turn_right(10)
fwl.turn_right(10)
fwl.turn_right(10)
fwl.turn_right(10)
fwl.turn_right(10)
fwl.turn_right(10)
fwl.turn_right(10)
fwl.turn_right(10)
fwl.turn_right(10)
fwl.turn_right(10)




# print(fwl)
# print(fwr)




rwl.speed_up(10)
rwl.speed_up(50)
rwl.speed_up(200)
rwl.speed_up(2000)
rwl.speed_up(5000000)


rwl.speed_down(10)
rwl.speed_down(100)
rwl.speed_down(50)
rwl.speed_down(1000)
rwl.speed_down(500)


# print(rwl)
# print(rwr)




#
# w2 = Wheel("para-djathtas")
# w3 = Wheel("mbrapa-majtas")
# w4 = Wheel("mbrapa-djathtas")
#
# w1.is_directed_forward()
#
# wf1 = WheelForward("majtas")
# wf2 = WheelForward("djathtas")
#
# wb1 = WheelBackward("majtas")
# wb2 = WheelBackward("djathtas")