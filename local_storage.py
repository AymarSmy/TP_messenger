import json
from classes import User, Channel, Message
from user_interface import UserInterface
class LocalStorage:
    def __init__(self, json_path: str):
        self.json_path = json_path
        self.server = self._load()

    def _load(self):
        with open(self.json_path) as j:
            server = json.load(j)
        server["users"] = [User(user["id"], user["name"]) for user in server["users"]]
        server["channels"] = [Channel(channel["id"], channel["name"], channel["members_id"]) for channel in server['channels']]
        server["messages"] = [Message(message["id"], message["reception_date"], message["sender_id"], message["channel"], message["content"]) for message in server["messages"]]
        return server

    def _save(self):
        server2 = {}
        server2['users'] = [{"id": user.id,
                             "name": user.name} for user in self.server['users']]
        server2['messages'] = [{"id": message.id,
                                "reception_date": message.reception_date,
                                "sender_id": message.sender_id,
                                "channel": message.channel_id,
                                "content": message.content} for message in self.server['messages']]
        server2['channels'] = [{
            "id": channel.id,
            "name": channel.name,
            "members_id": channel.members_id
        } for channel in self.server['channels']]
        with open(self.json_path, 'w') as json_server:
            json.dump(server2, json_server, indent=4)

    # --- Méthodes d'accès en lecture ---

    def get_users(self):
        return self.server["users"]

    def get_channels(self):
        return self.server["channels"]

    def get_messages(self):
        return self.server["messages"]

    # --- Méthodes de modification ---

    def create_user(self, user: User):
        self.server["users"].append(user)
        self._save()

    def delete_user(self, user: User):
        self.server["users"].remove(user)
        self._save()

    def create_channel(self, channel: Channel):
        self.server["channels"].append(channel)
        self._save()

    def delete_channel(self, channel: Channel):
        self.server["channels"].remove(channel) #On supprime le channel
        for message in self.server["messages"]: #On supprime tous les messages du channel en question
            if message.channel_id == channel.id:
                self.delete_message(message)
        self._save()

    def create_message(self, message: Message):
        self.server["messages"].append(message)
        self._save()

    def delete_message(self, message: Message): #Cette fonction n'est utile que pour des tests de création de messages
        self.server["messages"].remove(message)
        self._save()