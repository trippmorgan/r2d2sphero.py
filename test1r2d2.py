import asyncio
from bleak import BleakClient

address = "25B16450-58FD-1AC7-D75F-D9F2B6969811"
MODEL_NBR_UUID = "00020004-574f-4f20-5370-6865726f2121"

async def main(address):
    async with BleakClient(address) as client:
        model_number = await client.read_gatt_char(MODEL_NBR_UUID)
        print("Model Number: {0}".format("".join(map(chr, model_number))))

asyncio.run(main(address))