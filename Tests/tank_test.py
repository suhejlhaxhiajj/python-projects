from VehicleFactory.Classes.Components.tank_class import Tank

t1 : Tank = Tank("DIESEL")

over_fuel = t1.fill(20)
print(over_fuel)
over_fuel = t1.fill(50)
print(over_fuel)
over_fuel = t1.fill(50)
print(over_fuel)

t1.consume(0.5)
t1.consume(0.5)
t1.consume(0.5)
t1.consume(0.5)
t1.consume(50)
t1.consume(40)
t1.consume(60)





# print(t1)

# t1.fill(20)
# print(t1)


#
# t2 : Tank = Tank("PETROL")
# t2.fill(100)
# print(t2)
# t2.fill(50)
# print(t2)
# fuel = t2.consume(0.1)
# print(t2)
# print(fuel)