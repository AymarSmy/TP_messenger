from classes import User, Channel, Message
from local_storage import LocalStorage
from remote_storage import RemoteStorage



#Test mené par Gaspard Chupin

storage = LocalStorage('server.json')

def test_get_users():                                                                           # On teste la fonction get_users()
    L = storage.get_users()
    for user in L:
        assert type(user) == User

def test_get_channels():                                                                        # On teste la fonction get_channels()
    L = storage.get_channels()
    for chan in L:
        assert type(chan) == Channel
    
def test_get_messages():                                                                        # On teste la fonction get_messages()
    L = storage.get_messages()
    for mes in L:
        assert type(mes) == Message

def test_create_user():                                                                         # On teste la fonction create_user()
    usertest = User(10033616565, 'AliceTest')
    storage.create_user(usertest)
    assert usertest in storage.get_users()

def test_create_channel():                                                                      # On teste la fonction create_channel()
    channeltest = Channel(10233559, 'Channel_test', [10033616565])
    storage.create_channel(channeltest)
    assert channeltest in storage.get_channels()

def test_create_message():                                                                      # On teste la fonction create_message()
    message = Message(120326564965, 'maintenant', 10033616565, 10233559, 'test via pytest')
    storage.create_message(message)
    assert message in storage.get_messages()