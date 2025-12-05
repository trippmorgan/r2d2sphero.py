import asyncio
from bleak import BleakClient

address = "25B16450-58FD-1AC7-D75F-D9F2B6969811"

async def discover_services(address):
    async with BleakClient(address) as client:
        services = await client.get_services()
        for service in services:
            print(f"Service: {service.uuid}")
            for char in service.characteristics:
                print(f"  Characteristic: {char.uuid}, Properties: {char.properties}")

BATTERY_UUID = "00002a19-0000-1000-8000-00805f9b34fb"

async def main(address):
    async with BleakClient(address) as client:
        try:
            battery_level = await client.read_gatt_char(BATTERY_UUID)
            print(f"Battery Level: {int(battery_level[0])}%")
        except Exception as e:
            print(f"Error: {e}")

asyncio.run(main(address))

asyncio.run(discover_services(address))
