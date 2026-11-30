from VehicleFactory.Classes.SystemClasses.steering_system import SteeringSystem
from VehicleFactory.Classes.Components.engine_class import Engine
from VehicleFactory.Classes.BrakeClasses.foot_brakes import FootBrakes
from VehicleFactory.Classes.BrakeClasses.hand_brakes import HandBrakes
class ControlSystem:
    def __init__(self, engine: Engine, steering_system: SteeringSystem):
        print('Called "ControlSystem.__init__" Method')

        self.engine = engine
        self.steering_system = steering_system  # SteeringSystem is now passed in

        self.footBrakes = FootBrakes(self.steering_system)
        self.handBrakes = HandBrakes(self.steering_system)


        print("Control System initialized with all components.")
        print(self)

    def press_start_stop_button(self):
        print('Called "ControlSystem.press_start_stop_button" Method')
        if self.engine.is_on():
            self.engine.stop()
        else:
            self.engine.start()

    def press_pedal_brake(self, level: int):
        print('Called "ControlSystem.press_pedal_brake" Method')
        self.footBrakes.press(level)


    def release_pedal_brake(self, level: int):
        print('Called "ControlSystem.release_pedal_brake" Method')


    def press_gas_pedal(self, level: int):
        """
        Press the gas pedal and accelerate the car based on the level.
        Level should be between 0 and 100, representing the percentage of throttle.
        """
        print('Called "ControlSystem.press_gas_pedal" Method')

        if not self.engine.is_on():
            print("ALARM: Engine is OFF! Cannot press the gas pedal.")
            return

        if level < 0 or level > 100:
            print("ALARM: Gas pedal level must be between 0 and 100.")
            return

        # Calculate the speed increase based on the level.
        self.engine.speed_up(level)
        self.steering_system.transmission.speed_up(level)  # Sync transmission with the engine
        print(f"Accelerated with {level}% throttle.")

    def release_gas_pedal(self, level: int):
        """
        Release the gas pedal and decelerate the car based on the level.
        Level should be between 0 and 100, representing the percentage of throttle to release.
        """
        print('Called "ControlSystem.release_gas_pedal" Method')

        if not self.engine.is_on():
            print("ALARM: Engine is OFF! Cannot release the gas pedal.")
            return

        if level < 0 or level > 100:
            print("ALARM: Gas pedal release level must be between 0 and 100.")
            return

        # Calculate the speed decrease based on the level.
        self.engine.speed_down(level)
        self.transmission.speed_down(level)  # Sync transmission with the engine
        print(f"Decelerated with {level}% throttle release.")

    def apply_hand_brake(self):
        """
        Apply the handbrake.
        """
        print('Called "ControlSystem.apply_hand_brake" Method')
        self.handBrakes.activate()  # Activate the handbrake

    def release_hand_brake(self):
        """
        Release the handbrake.
        """
        print('Called "ControlSystem.release_hand_brake" Method')
        self.handBrakes.deactivate()  # Deactivate the handbrake

    def turn_left(self, degree: int):
        """
        Turn the car's steering left by the specified degree using the SteeringSystem.
        """
        print(f'Called "ControlSystem.turn_left" Method with {degree} degrees.')
        self.steering_system.turn_left(degree)

    def turn_right(self, degree: int):
        """
        Turn the car's steering right by the specified degree using the SteeringSystem.
        """
        print(f'Called "ControlSystem.turn_right" Method with {degree} degrees.')
        self.steering_system.turn_right(degree)



    def check_fuel_level(self):
        print('Called "ControlSystem.check_fuel_level" Method')
        print(f"Current Fuel Level: {self.engine.tank.fuel_level}/{self.engine.tank.MAX_LEVEL}")

    def check_system_status(self):
        print('Called "ControlSystem.check_system_status" Method')
        print(
            f"Engine: {self.engine}\nBrakes: Foot-{self.footBrakes}, Hand-{self.handBrakes}")



    def __str__(self):
        return f"Control System: Engine-[{self.engine}] | Brakes-[Foot: {self.footBrakes}, Hand: {self.handBrakes}]"
