# import json
# from channels.generic.websocket import AsyncWebsocketConsumer
#
#
# class FlightConsumer(AsyncWebsocketConsumer):
#
#     async def connect(self):
#         await self.channel_layer.group_add(
#             "flights",
#             self.channel_name
#         )
#
#         await self.accept()
#
#     async def disconnect(self, close_code):
#         await self.channel_layer.group_discard(
#             "flights",
#             self.channel_name
#         )
#
#     async def flight_update(self, event):
#         await self.send(text_data=json.dumps({
#             "flight_id": event["flight_id"],
#             "status": event["status"],
#         }))
#
# from channels.generic.websocket import AsyncWebsocketConsumer
#
#
# class FlightConsumer(AsyncWebsocketConsumer):
#
#     async def connect(self):
#         print("WEBSOCKET: CONNECT RECEIVED")
#         await self.accept()
#         print("WEBSOCKET: ACCEPTED")
#
#     async def disconnect(self, close_code):
#         print("WEBSOCKET: DISCONNECTED", close_code)

import json
from channels.generic.websocket import AsyncWebsocketConsumer


class FlightConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.group_name = "flights"

        # Dołączamy do grupy wszystkich klientów obserwujących loty
        await self.channel_layer.group_add(self.group_name, self.channel_name)

        await self.accept()

        print("WEBSOCKET CONNECTED TO FLIGHTS GROUP")

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.group_name, self.channel_name)

    async def flight_update(self, event):
        await self.send(
            text_data=json.dumps(
                {
                    "type": "flight_update",
                    "flight_id": event["flight_id"],
                    "status": event["status"],
                }
            )
        )
