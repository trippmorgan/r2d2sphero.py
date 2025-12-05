import time
from spherov2 import scanner
from spherov2.sphero_edu import SpheroEduAPI
from spherov2.sphero_edu import EventType
from spherov2.types import Color

# Global collision counter
collision_count = 0

def on_collision(api):
    global collision_count
    collision_count += 1

    print(f"Collision {collision_count} detected!")  # Print collision message

    # Stop movement
    api.stop_roll()

    # Change LED to red briefly
    api.set_main_led(Color(255, 0, 0))  # Red
    time.sleep(0.5)

    # Turn 90 degrees to the right (or left)
    new_heading = (api.get_heading() + 90) % 360
    api.set_heading(new_heading)

    # Reset LED to another color (e.g., purple) and roll again
    api.set_main_led(Color(255, 0, 255))  # Purple
    api.set_speed(60)

# Try to find and connect to a Sphero toy
toy = scanner.find_toy()
if toy:
    with SpheroEduAPI(toy) as droid:
        # Register the collision event
        droid.register_event(EventType.on_collision, on_collision)

        # Set initial LED and start rolling
        droid.set_main_led(Color(0, 0, 255))  # Blue
        droid.set_speed(60)

        # Main loop: wait until 4 collisions occur
        try:
            while collision_count < 4:
                time.sleep(0.1)

            # Once 4 collisions are reached, stop the robot
            print("4 collisions detected! Stopping.")
            droid.stop_roll()
            droid.set_main_led(Color(255, 255, 0))  # Yellow
            time.sleep(1)

        except KeyboardInterrupt:
            print("Program interrupted by user.")

else:
    print("No Sphero toy found.")
