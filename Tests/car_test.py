from VehicleFactory.Classes.car_class import Car

car1 : Car = Car(4, "BMW", "DIESEL", 3000)
car1.fill(100)

car1.control_system.press_start_stop_button()

#
# # print("Use CAR")
# car1.start()
# car1.turn_left(degree=15)
# # car1.turn_left(degree=15)
# # car1.turn_left(degree=15)
# # car1.turn_left(degree=15)
# # car1.turn_left(degree=15)
# # car1.turn_left(degree=15)
# # car1.turn_left(degree=15)
#
# car1.accelerate(50)
# car1.turn_left(30)
# car1.decelerate(20)
# car1.stop()