import asyncio
from bleak import BleakScanner

async def main():
    devices = await BleakScanner.discover()
    for d in devices:
        print(d)

asyncio.run(main())

#25B16450-58FD-1AC7-D75F-D9F2B6969811: D2-9BD0
