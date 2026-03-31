from classes import User, Channel, Message
from local_storage import LocalStorage
from remote_storage import RemoteStorage



#Test mené par Gaspard Chupin

# Il vaut mieux créer un fichier vide au début de chaque
# test et le supprimer à la fin. Sinon le résultat de vos
# tests risque d'être influencé par ce qui est dans server.json,
# et qui peut changer d'une fois sur l'autre.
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
    storage.delete_user(usertest)                                                               # Ligne rajoutée par Aymar pour supprimer le user après l'avoir créé

def test_create_channel(): 
    usertest = User(10033616566, 'AliceTest')
    storage.create_user(usertest)                                                                     # On teste la fonction create_channel()
    channeltest = Channel(10233559, 'Channel_test', [10033616565])
    storage.create_channel(channeltest)
    assert channeltest in storage.get_channels()
    storage.delete_channel(channeltest)
    storage.delete_user(usertest)                                                         #Idem

def test_create_message(): 
    usertest = User(10033616567, 'AliceTest')
    storage.create_user(usertest)                                                                     # On teste la fonction create_channel()
    channeltest = Channel(10233560, 'Channel_test', [usertest.id])
    storage.create_channel(channeltest)                                                                     # On teste la fonction create_message()
    messagetest = Message(120326564965, 'maintenant', usertest.id, channeltest.id, 'test via pytest')
    storage.create_message(messagetest)
    assert messagetest in storage.get_messages()
    storage.delete_message(messagetest)
    storage.delete_channel(channeltest)
    storage.delete_user(usertest)                                                         #Idem