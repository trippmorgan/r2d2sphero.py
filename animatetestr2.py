import time
from spherov2 import scanner
from spherov2.sphero_edu import SpheroEduAPI
from spherov2.types import Color
from spherov2.sphero_edu import EventType

# Initialize collision count
collision_count = 0

# Define the collision event handler
def on_collision(api):
    global collision_count
    collision_count += 1
    print(f"Collision {collision_count} detected!")

    # Stop and react to collision
    api.stop_roll()
    api.set_main_led(Color(255, 0, 0))  # Red LED
    time.sleep(0.5)
    api.set_heading((api.get_heading() + 180) % 360)  # Turn around
    api.set_main_led(Color(255, 22, 255))  # Restore LED color
    api.set_speed(100)  # Continue rolling

toy = scanner.find_toy()
if toy:
    with SpheroEduAPI(toy) as droid:
        droid.register_event(EventType.on_collision, on_collision)
        droid.set_main_led(Color(0, 0, 255))
        droid.set_speed(60)
        time.sleep(2)
        droid.set_speed(0)

        # Let the robot move indefinitely until 4 collisions are detected
        try:
            while collision_count < 4:
                time.sleep(0.1)

            # Stop after 4 collisions
            print("Ouch! 4 collisions detected.")
            droid.stop_roll()
            droid.set_main_led(Color(255, 255, 0))  # Yellow LED
        except KeyboardInterrupt:
            print("Program interrupted.")
            droid.stop_roll()
else:
    print("No Sphero toy found.")
