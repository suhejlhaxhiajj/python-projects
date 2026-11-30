from VehicleFactory.Classes.Components.tank_class import Tank
from VehicleFactory.Classes.SystemClasses.steering_system import SteeringSystem

class Engine:
    MAX_RPM : int = 10000
    ALLOWED_FUEL_TYPES: set = {"DIESEL", "PETROL", "HYDROGEN"}

    def __init__(self, power : int, fuel_type, tank : Tank, steering_system: SteeringSystem):
        print('Called "Engine.__init__" Method')
        if fuel_type not in self.ALLOWED_FUEL_TYPES:
            raise ValueError(
                f"ERROR: Invalid fuel type '{fuel_type}'. Allowed types: {', '.join(self.ALLOWED_FUEL_TYPES)}")

        if fuel_type != tank.fuel_type:
            raise ValueError(
                f"ERROR - Failed Creating Engine since the provided tank is not accepted because it's not the same type as the engine. "
                f"Tank: {tank.fuel_type} | Engine: {fuel_type}"
            )

        self.power = power
        self.rpm = 0
        self.status = "OFF"  # ON or OFF
        self.fuel_type = fuel_type
        self.tank = tank  # Reference to the tank
        self.steering_system = steering_system

        print("New Engine just Created with the default data and the input characteristics")
        print(self)

    def start (self):
        print('Called "Engine.start" Method')
        if self.is_on():
            print("ALARM: Engine is Currently ON!")
            return False
        else:
            if not self.tank.is_empty():
                self.tank.consume(0.1)  # Consume 0.1 liter to start
                self.speed_up(10)
                self.status = "ON"
                print("Engine turned ON")
                print(self)
            else:
                print("ALARM: Not enough fuel to start the engine.")
                print(self)
                return True

    def stop (self):
        print('Called "Engine.stop" Method')
        if not self.is_on():
            print("ALARM: Engine is Currently OFF!")
            print(self)
            return False
        else:
            self.speed_down(100)
            self.status = "OFF"
            print("Engine turned OFF")
            print(self)
            return True

    def speed_up(self, level : int):  # 0 - 100%
        print('Called "Engine.speed_up" Method')
        rpm_old_level = self.rpm
        if not self.tank.is_empty():
            fuel_needed = level / 50  # Example: consumes 1 liter for 50% acceleration

            self.rpm = min(self.rpm + self.MAX_RPM * level / 100, self.MAX_RPM)

            if self.rpm > rpm_old_level: # do konsumohet karburant vetem ne rastin qe rpm ka rritur xhirot.
                self.tank.consume(fuel_needed)

            print(f"Engine speed increased. RPM: {self.rpm}")
            # @todo speedup steersing system -> transmitor -> 2 rear wheels
            self.steering_system.transmission.speed_up(level)
            print(self)
            return True
        else:
            print("ALARM: Not enough fuel to speed up!")
            print(self)
            return False

    def speed_down(self, level: int):  # 0 - 100%
        print('Called "Engine.speed_down" Method')
        #STOP ENGINE
        if level == 100:
            self.rpm = 0
            print("Engine Just Stopped!")
        #DECREASE engine
        else:
            self.rpm = max(self.rpm - self.MAX_RPM * level / 100, 0)
        print(f"Engine speed decreased. RPM: {self.rpm}")
        # @todo speed-down steersing system -> transmitor -> 2 rear wheels
        self.steering_system.transmission.speed_down(level)
        print(self)
        return True

    def is_on(self):
        print('Called "Engine.is_on" Method')
        if self.status == "ON":
            print("Engine is ON")
            return True
        else:
            print("Engine is OFF")
            return False

    def __str__(self):
        return f"Engine Status: status: {self.status} | power: {self.power} | rpm: {self.rpm} | MAX_RPM {self.MAX_RPM}"
