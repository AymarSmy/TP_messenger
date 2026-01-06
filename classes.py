class User:
    def __init__(self, id:int, name:str):
        self.id = id
        self.name = name

class Channel:
    def __init__(self, id:int, name:str, members_id:list[int]):
        self.id = id
        self.name = name
        self.members_id = members_id

class Message:
    def __init__(self, id:int, reception_date:str, sender_id:int, channel_id: int, content:str):
        self.id=id
        self.reception_date=reception_date
        self.sender_id=sender_id
        self.channel_id=channel_id
        self.content=content