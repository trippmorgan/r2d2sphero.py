import time
from spherov2 import scanner
from spherov2.sphero_edu import SpheroEduAPI
from spherov2.types import Color
from spherov2.scanner import find_toys

toys = find_toys(timeout=5.0)
for toy in toys:
    print(f"Found toy: {toy.name}, Address: {toy.address}")

# Find and connect to a nearby Sphero robot
toy = scanner.find_toy()

# Use SpheroEduAPI to control the toy
with SpheroEduAPI(toy) as droid:
    droid.set_main_led(Color(r=0, g=0, b=255))  # Set the main LED to blue
    droid.set_speed(30)  # Move the robot forward at speed 60
    time.sleep(2)  # Move for 2 seconds
    droid.set_speed(0)  # Stop the robot
    droid.set_main_led(Color(r=255, g=0, b=0))  # Set the main LED to red
