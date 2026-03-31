import requests
from classes import User, Channel, Message

class RemoteStorage:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")

    # -------------------------
    # USERS
    # -------------------------

    def get_users(self) -> list[User]:
        url = f"{self.base_url}/users"
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        return [User(u["id"], u["name"]) for u in data]

    def create_user(self, user: User):
        url = f"{self.base_url}/users/create"
        payload = {
            "id": user.id,
            "name": user.name
        }
        response = requests.post(url, json=payload)
        response.raise_for_status()
        return response.json()

    # -------------------------
    # CHANNELS
    # -------------------------

   
    def get_channel_members(self, channel_id: int):
        response = requests.get(f"{self.base_url}/channels/{channel_id}/members")
        response.raise_for_status()
        data = response.json()
        return [user["id"] for user in data]
    
    def get_channels(self) -> list[Channel]:
        url = f"{self.base_url}/channels"
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        return [Channel(c["id"], c["name"], self.get_channel_members(c["id"])) for c in data]
    
    def get_channel_messages(self, channel_id: int):
        response = requests.get(f"{self.base_url}/channels/{channel_id}/messages")
        response.raise_for_status()
        data = response.json()
        L = []
        for m in data:
            # A priori ce if est inutile, le serveur ne vous renvoie que
            # les messages du channel
            if m["channel_id"] == channel_id:
                L.append(Message(m["id"], m["reception_date"], m["sender_id"], m["channel_id"], m["content"]))
        return L
    def create_channel(self, channel: Channel):
        url = f"{self.base_url}/channels/create"
        payload = {
            "id": channel.id,
            "name": channel.name,
            "members_id": channel.members_id
        }
        response = requests.post(url, json=payload)
        response.raise_for_status()
        return response.json()
    
    def join_channel(self, channel_id:int, login: int):
        url = f"{self.base_url}/channels/{channel_id}/join"
        payload = {
            "user_id": login
        }
        response = requests.post(url, json=payload)
        response.raise_for_status()
        return response.json()

    # -------------------------
    # MESSAGES
    # -------------------------

    def get_messages(self) -> list[Message]:
        url = f"{self.base_url}/messages"
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        return [
            Message(
                m["id"],
                m["reception_date"],
                m["sender_id"],
                m["channel_id"],
                m["content"]
            )
            for m in data
        ]
    def create_message(self, message: Message):
        url = f"{self.base_url}/channels/{message.channel_id}/messages/post"
        payload = {
            "id": message.id,
            "reception_date": message.reception_date,
            "sender_id": message.sender_id,
            "channel": message.channel_id,
            "content": message.content
        }
        response = requests.post(url, json=payload)
        response.raise_for_status()
        return response.json()

    

