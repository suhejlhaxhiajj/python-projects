import pygame
import time
from objects import car

# Initialize pygame
pygame.init()

# Set up the window size
screen = pygame.display.set_mode((400, 300))
pygame.display.set_caption("Car Simulation")

print("USER KEYBOARD CONTROL TO STIMULATE THE CAR")
print("F - FILL Car")
print("ENTER - START/STOP CAR")
print("< - Go Left")
print("> - Go Right")
print("^ - Accelerate Speed")
print("v - Decelerate Speed")
print("SPACE - SHIFT HAND BREAKES")
print("ESC - ESCAPE")


# Control keys
LEFT_KEY = pygame.K_LEFT
RIGHT_KEY = pygame.K_RIGHT
UP_KEY = pygame.K_UP
DOWN_KEY = pygame.K_DOWN
SPACE_KEY = pygame.K_SPACE
ENTER_KEY = pygame.K_RETURN  # Enter key
ESCAPE = pygame.K_ESCAPE
D_KEY = pygame.K_d
R_KEY = pygame.K_r
N_KEY = pygame.K_n
F_KEY = pygame.K_f

# Car and controls


def main():
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # Handle key presses
            if event.type == pygame.KEYDOWN:
                key_actions = {
                    F_KEY: lambda: car.fill(20),
                    ENTER_KEY: lambda: car.control_system.press_start_stop_button(),
                    D_KEY: lambda: car.control_system.go_forward(),
                    R_KEY: lambda: car.control_system.go_backward(),
                    N_KEY: lambda: car.control_system.set_neutral(),
                    LEFT_KEY: lambda: car.control_system.turn_left(5),
                    RIGHT_KEY: lambda: car.control_system.turn_right(5),
                    UP_KEY: lambda: car.control_system.press_gas_pedal(10),
                    DOWN_KEY: lambda: car.control_system.press_pedal_brake(10),
                    SPACE_KEY: lambda: car.control_system.apply_hand_brake(),
                    # ESCAPE: lambda: {running = False}  # Custom function for quitting
                }

                action = key_actions.get(event.key)
                if action:
                    action()  # Execute the function


        # Refresh display
        screen.fill((0, 0, 0))
        pygame.display.flip()

        # Add a small delay to allow for user control responsiveness
        time.sleep(0.1)

    pygame.quit()


 #Start the simulation
main()

