import time
from spherov2 import scanner
from spherov2.sphero_edu import SpheroEduAPI
from spherov2.types import Color

# List of sound names (replace with actual names if available)
sound_names = [
    "r2d2_chatter_01",
    "r2d2_chatter_02",
    "r2d2_chatter_03",
    "r2d2_happy",
    "r2d2_sad",
    "r2d2_scared",
    "r2d2_excited",
    # Add more sound names as needed from the library or documentation
]

# Find and connect to a nearby Sphero robot
toy = scanner.find_toy()
if not toy:
    print("No Sphero robot found. Please ensure it's powered on and nearby.")
    exit()

# Use SpheroEduAPI to control the toy
with SpheroEduAPI(toy) as droid:
    droid.set_main_led(Color(r=0, g=0, b=255))  # Set the main LED to blue

    for sound_name in sound_names:
        try:
            print(f"Playing sound: {sound_name}")
            droid.play_audio(sound_name)  # Play the current sound
            time.sleep(3)  # Wait for 3 seconds
        except Exception as e:
            print(f"Error playing sound {sound_name}: {e}")
    
    # Reset the LED to red after completing the sound cycle
    droid.set_main_led(Color(r=255, g=0, b=0))
    print("Sound cycle completed.")
