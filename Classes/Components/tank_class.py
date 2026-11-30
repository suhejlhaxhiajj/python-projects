class Tank:
    MAX_LEVEL : int = 120
    ALLOWED_FUEL_TYPES: set = {"DIESEL", "PETROL"}
    fuel_type: str
    fuel_level: float

    def __init__(self, fuel_type : str):
        print('Called "Tank.__init__" Method')
        if fuel_type not in self.ALLOWED_FUEL_TYPES:
            raise ValueError(
                f"ERROR: Invalid fuel type '{fuel_type}'. Allowed types: {', '.join(self.ALLOWED_FUEL_TYPES)}")

        self.fuel_level = 0
        self.fuel_type = fuel_type
        print(f"Just created a new tank with the default data and the input characteristics")
        print(self)

    def fill(self, fuel_level: float):
        print('Called "Tank.fill" Method')

        if self.fuel_level + fuel_level <= self.MAX_LEVEL:
            self.fuel_level += fuel_level
        else:
            available_fuel_level =  self.MAX_LEVEL - self.fuel_level
            over_fuel = fuel_level - available_fuel_level

            print(f"ALARM: The fuel_level is over the AVAILABLE CAPACITY {fuel_level}/{available_fuel_level}")

            self.fuel_level += available_fuel_level # e njejte nese do i jepnim max e kapacitetit
            print(self)
            return over_fuel

        # self.fuel_level = min(self.fuel_level + fuel_level, self.MAX_LEVEL)
        print(f"The tank just filled with {fuel_level} liters")
        print(self)
        return 0

    def consume(self, fuel_level: float):
        print('Called "Tank.consume" Method')

        if self.fuel_level - fuel_level >= 0:
            available_fuel = fuel_level
        else:
            print(f"ALARM: sarboratori nuk ka nivelin e kerkuar te karburantit! {fuel_level}/{self.fuel_level} liters")
            available_fuel = self.fuel_level

        self.fuel_level -= available_fuel
        print(f"The tank just consumed {available_fuel}/{self.fuel_level} liters")

        print(self)
        return available_fuel

    def is_empty(self):
        print('Called "Tank.is_empty" Method')
        if self.fuel_level == 0:
            print("ALARM: Tank is Empty")
            return True
        else:
            print("Tank is not Empty")
            return False

    def is_running_out(self):
        print('Called "Tank.is_running_out" Method')
        if self.fuel_level < 1: # te ndizet llampa e kuqe
            print("ALARM: Fuel is Running Out")
            return True
        else:
            print("Fuel is not Running Out")
            return False

    def __str__(self):
        print('Called "Tank.__str__" Method')
        return f"Fuel Status: {self.fuel_level}/{self.MAX_LEVEL} {self.fuel_type}"
