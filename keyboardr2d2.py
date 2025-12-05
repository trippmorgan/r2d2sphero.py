
# This script demonstrates how to control Sphero RVR using keyboard inputs.
# The script allows you to move the robot forward, backward, left, and right using the W, A, S, and D keys.
# You can adjust the speed using the Q and E keys, stop the robot using the SPACE key, and exit the program using the ESC key.
# The script must be run with sudo privileges to access the keyboard inputs.
##sudo python /Users/trippmorgan/Documents/r2d2sphero.py/keyboardr2d2.py
import time
import keyboard
from spherov2.scanner import find_toys
from spherov2.sphero_edu import SpheroEduAPI
from spherov2.types import Color

def main():
    # Discover Sphero toys within 5 seconds
    toys = find_toys(timeout=5.0)
    if not toys:
        print("No Sphero toys found.")
        return

    # Print the discovered toys
    for i, toy in enumerate(toys):
        print(f"Found toy #{i + 1}: {toy.name}, Address: {toy.address}")

    # Connect to the first toy found
    toy = toys[0]
    print(f"\nConnecting to the first toy: {toy.name}")
    with SpheroEduAPI(toy) as droid:
        print("Connected to Sphero! Use keys [W/A/S/D] to move, [Q/E] to adjust speed, [SPACE] to stop, [ESC] to quit.")

        # Set some initial values
        speed = 60  # initial rolling speed
        heading = 0
        droid.set_main_led(Color(0, 255, 0))  # Green LED to indicate "ready"

        try:
            while True:
                # Check for ESC to exit
                if keyboard.is_pressed('esc'):
                    print("Exiting...")
                    break

                # Increase speed (Q)
                if keyboard.is_pressed('q'):
                    speed = min(speed + 5, 255)  # Sphero speed range is 0-255
                    print(f"Speed up: {speed}")
                    time.sleep(0.2)  # Debounce to avoid repeated triggers

                # Decrease speed (E)
                if keyboard.is_pressed('e'):
                    speed = max(speed - 5, 0)
                    print(f"Speed down: {speed}")
                    time.sleep(0.2)  # Debounce to avoid repeated triggers

                # Move forward (W)
                if keyboard.is_pressed('w'):
                    heading = 0
                    droid.set_heading(heading)
                    droid.set_speed(speed)
                    time.sleep(0.1)

                # Move backward (S)
                if keyboard.is_pressed('s'):
                    heading = 180
                    droid.set_heading(heading)
                    droid.set_speed(speed)
                    time.sleep(0.1)

                # Move left (A)
                if keyboard.is_pressed('a'):
                    heading = 270
                    droid.set_heading(heading)
                    droid.set_speed(speed)
                    time.sleep(0.1)

                # Move right (D)
                if keyboard.is_pressed('d'):
                    heading = 90
                    droid.set_heading(heading)
                    droid.set_speed(speed)
                    time.sleep(0.1)

                # Stop roll (SPACE)
                if keyboard.is_pressed('space'):
                    droid.stop_roll()
                    time.sleep(0.2)  # Debounce

                # Small delay to free CPU a bit
                time.sleep(0.05)

        except KeyboardInterrupt:
            # Handle Ctrl + C gracefully
            print("Program interrupted by user.")

    print("Disconnected from Sphero.")

if __name__ == "__main__":
    main()
