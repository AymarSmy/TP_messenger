from datetime import datetime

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
L_chan = [channel['id'] for channel in server['channels']]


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
    print('a. Add user')
    print('m. Main menu')
    print('x. Leave')
    choice = input('Enter a choice and press <Enter>: ')
    if choice == 'x':
        print('Bye')
        return None
    elif choice == 'm':
        return menu_principal()
    elif choice == 'a':
        user = input('')

def list_channel():
    print('===Channel list===')
    print('\n')
    for channel in server['channels']:
        idchannel = str(channel['id']) + '. ' + channel['name']
        print(idchannel)
    print('\n')
    print('m. Main menu')
    print('x. Leave')
    choice_chan = input('Select a group: ')
    if choice_chan == 'x':
        print('Bye !')
        return None
    elif choice_chan == 'm':
        return menu_principal()
    else:
        return channel_message_list(choice_chan)
    

def channel_message_list(choice_chan):
    print('===Message list===')
    print('\n')
    for message in server['messages']:
        if str(message['channel']) == choice_chan:
            head = str(message['id']) + '. ' + 'Reçu le ' + str(message['reception_date'])
            Chan = 'Channel : ' + str(message['channel']) + '. '+  server['channels'][L_chan.index(message['channel'])]['name']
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

    return list_user()

menu_principal()