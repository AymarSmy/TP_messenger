from datetime import datetime
import json

server = {
    'users': [
        {'id': 41, 'name': 'Alice'},
        {'id': 23, 'name': 'Bob'}
    ],
    'channels': [
        {'id': 12, 'name': 'Town square', 'member_ids': [41, 23]}
    ],
    'messages': [
        {
            'id': 18,
            'reception_date': datetime.now(),
            'sender_id': 41,
            'channel': 12,
            'content': 'Hi 👋'
        }
    ]
}

L_user = [user['id'] for user in server['users']]
L_username = [user['name'] for user in server['users']]
L_chan_id = [channel['id'] for channel in server['channels']]
L_chan_name = [channel['name'] for channel in server['channels']]



def menu_principal():
    print('=== Messenger ===')
    print('1. See users')
    print('2. See channels')
    print('\n')
    print('x. Leave')
    choice = input('Select an option: ')
    if choice == 'x':
        print('Bye!')
        return None
    elif choice == '1':
        return list_user()
    elif choice == '2':
        return list_channel()
    
def list_user():
    print('===User list===')
    print('\n')
    for user in server['users']:
        idnom = str(user['id']) + '. ' + user['name']
        print(idnom)
    print('\n')
    print('a. Add users')
    print('m. Main menu')
    print('x. Leave')
    choice = input('Enter a choice and press <Enter>: ')
    if choice == 'x':
        print('Bye')
        return None
    elif choice == 'm':
        return menu_principal()
    elif choice == 'a':
        return add_user()

def list_channel():
    print('===Channel list===')
    print('\n')
    for channel in server['channels']:
        idchannel = str(channel['id']) + '. ' + channel['name']
        print(idchannel)
    print('\n')
    print('a. Add channel')
    print('m. Main menu')
    print('x. Leave')
    choice_chan = input('Select a group: ')
    if choice_chan == 'x':
        print('Bye !')
        return None
    elif choice_chan == 'm':
        return menu_principal()
    elif choice_chan == 'a':
        return add_channel()
    else:
        return channel_message_list(choice_chan)
    

def channel_message_list(choice_chan):
    print('===Message list===')
    print('\n')
    for message in server['messages']:
        if str(message['channel']) == choice_chan:
            head = str(message['id']) + '. ' + 'Reçu le ' + str(message['reception_date'])
            Chan = 'Channel : ' + str(message['channel']) + '. '+  server['channels'][L_chan_id.index(message['channel'])]['name']
            txt = str(message['sender_id']) + '. ' + server['users'][L_user.index(message['sender_id'])]['name'] + ' : ' + message['content']
            print(head)
            print(Chan)
            print(txt)
            print('\n')
    print('c. Channel List')
    print('m. Main menu')
    print('x. Leave')
    choice = input('Select a choice and press <Enter> : ')
    if choice == 'x':
        print('Bye')
        return None
    elif choice == 'c':
        return list_channel()
    elif choice == 'm':
        return menu_principal()

def add_user():
    username = input('Select usernames : ')
    if len(username.split(',')) > 1:
        L_username = [user.strip() for user in username.split(',')]
        user_id = input('Select ID for users : ')
        L_userid = [int(id.strip()) for id in user_id.split(',')]
        for i in range(len(L_username)):
            if L_userid[i] not in L_user:
                print(str(L_userid[i]) + ' is already taken as ID')
                return add_user()
            server['users'].append({'id': L_userid[i], 'name': L_username[i]})
            L_user.append(L_userid[i])
            L_username.append(L_username[i])
    else:
        user_id = input('Select ID for user : ')
        if user_id not in L_user:
            print('This ID is already taken')
            return add_user()
        server['users'].append({'id': int(user_id), 'name': username})
        L_user.append(int(user_id))
        L_username.append(username)
    return list_user()

def add_channel():
    channel = input('Select a name for the channel : ')
    id = input('Select an ID for the channel : ')
    L = []
    members_input = input('Select members of this channel : ')
    members = [user.strip() for user in members_input.split(',')]
    for member in members:
        for user in server['users']:
            if member == user['name']:
                L.append(user['id'])
    server['channels'].append({'id': id, 'name': channel, 'member_ids': L})
    if L == []:
        print('These users do not exist')
        return add_channel()
    else:
        return list_channel()



menu_principal()
