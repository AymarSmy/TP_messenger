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

print('=== Messenger ===')
print('1. See users')
print('2. See channels')
print('\n')
print('x. Leave')
choice = input('Select an option: ')
if choice == 'x':
    print('Bye!')
elif choice == '1':
    for user in server['users']:
        print(user['id'], '. ', user['name'], sep='')
elif choice == '2':
    print('===Channel list===')
    for channel in server['channels']:
        print(channel['id'], '. ' , channel['name'], sep='')
    print('\n')
    print('x. Leave')
    choice_chan = input('Select a group: ')
    if choice_chan == 'x':
        print('Bye !')
    elif choice_chan == 'message':
        print('===Message list===')
        for message in server['messages']:
            print(message['id'], '. ', )
else:
    print('unknown Choice', choice)