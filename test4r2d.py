import asyncio
from bleak import BleakScanner

async def discover():
    devices = await BleakScanner.discover()
    for d in devices:
        print(f"Device: {d}, Address: {d.address}")

asyncio.run(discover())
