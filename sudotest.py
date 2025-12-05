import subprocess
import os
import getpass

# Get password securely - never hardcode passwords!
password = os.environ.get("SUDO_PASSWORD") or getpass.getpass("Enter sudo password: ")
cmd = "brew update"

process = subprocess.Popen(
    ["sudo", "-S"] + cmd.split(),
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
)
output, error = process.communicate(password + "\n")

print(output)
print(error)
