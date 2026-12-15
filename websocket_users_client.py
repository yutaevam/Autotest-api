import asyncio

import websockets

async def client():
    uri = "ws://localhost:8765"
    async with websockets.connect(uri) as websocket:
        message = "Привет, сервер!"
        print(message)
        await websocket.send(message)

        counter = 0
        for _ in range(5):
            response = await websocket.recv()
            counter += 1
            print(f"{counter} Сообщение пользователя: {response}")

asyncio.run(client())