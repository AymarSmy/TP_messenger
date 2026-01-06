from datetime import datetime
import json

from classes import User, Channel, Message
from local_storage import LocalStorage
from remote_storage import RemoteStorage

#Json_name = "server.json"
#storage = LocalStorage(Json_name)

storage = RemoteStorage("https://groupe5-python-mines.fr")


L_user = [user.id for user in storage.get_users()]
L_user_name = [user.name for user in storage.get_users()]
#L_chan_id = [channel.id for channel in storage.get_channels()]
#L_chan_name = [channel.name for channel in storage.get_channels()]
#L_message_id =[message.id for message in storage.get_messages()]


def menu_principal():
    print("=== Messenger ===")
    print("1. See users")
    print("2. See channels")
    print("\n")
    print("x. Leave")
    choice = input("Select an option: ")
    if choice == "x":
        print("Bye!")
        return None
    elif choice == "1":
        return list_user()
    elif choice == "2":
        return list_channel()
    
def list_user():
    print("===User list===")
    print("\n")
    for user in storage.get_users():
        idnom = str(user.id) + ". " + user.name
        print(idnom)
    print("\n")
    print("a. Add users")
    print("m. Main menu")
    print("x. Leave")
    choice = input("Enter a choice and press <Enter>: ")
    if choice == "x":
        print("Bye")
        return None
    elif choice == "m":
        return menu_principal()
    elif choice == "a":
        return add_user()

def list_channel():
    print("===Channel list===")
    print("\n")
    for channel in storage.get_channels():
        idchannel = str(channel.id) + ". " + channel.name
        print(idchannel)
    print("\n")
    print("a. Add channel")
    print("m. Main menu")
    print("x. Leave")
    choice_chan = input("Select a group: ")
    if choice_chan == "x":
        print("Bye !")
        return None
    elif choice_chan == "m":
        return menu_principal()
    elif choice_chan == "a":
        return add_channel()
    else:
        return channel_message_list(choice_chan)
    

def channel_message_list(choice_chan):
    print("===Message list===")
    print("\n")
    for message in storage.get_messages():
        if str(message.channel_id) == choice_chan:
            head = str(message.id) + ". " + "Reçu le " + str(message.reception_date)
            txt = '           ' + str((message.sender_id)) + ". " + storage.get_users()[L_user.index(message.sender_id)].name + " : " + message.content
            print(head)
            print(txt)
    print('\n')
    print("s. Send message")
    print("a. Add a user to this group")        
    print("c. Channel List")
    print("m. Main menu")
    print("x. Leave")
    choice = input("Select a choice and press <Enter> : ")
    if choice == "x":
        print("Bye")
        return None
    elif choice == "c":
        return list_channel()
    elif choice == "m":
        return menu_principal()
    elif choice == "s":
        add_message(choice_chan)
    elif choice == "a":
        return add_user_to_channel(choice_chan)
    
def add_user_to_channel(channel_id_str):
    chan_name = L_chan_name[L_chan_id.index(int(channel_id_str))]
    print("=== Add a user to" + channel_id_str + '. ' + chan_name + "===")
    print('\n')
    for user in storage.get_users():
        idnom = str(user.id) + ". " + user.name
        print(idnom)
    user_id = input("Select the user you want to add to the channel : ")
    channels = storage.get_channels()
    channel = channels[L_chan_id.index(int(channel_id_str))]
    if int(user_id) in channel.members_id:
        print("This user is already in the channel")
    else:
        channel.members_id.append(int(user_id))
        storage._save()  # ou mieux : créer une méthode update_channel() dans LocalStorage
    return channel_message_list(channel_id_str)



def add_user():
    username = input("Select usernames : ")
    if len(username.split(",")) > 1:
        L_username = [user.strip() for user in username.split(",")]
        user_id = input("Select ID for users : ")
        L_userid = [int(id.strip()) for id in user_id.split(",")]
        for i in range(len(L_username)):
            if L_userid[i] in L_user:
                print(str(L_userid[i]) + " is already taken as ID")
                return add_user()
            storage.create_user(User(L_userid[i], L_username[i]))
            L_user.append(L_userid[i])
            L_user_name.append(L_username[i])
    else:
        user_id = input("Select ID for user : ")
        if user_id in L_user:
            print("This ID is already taken")
            return add_user()
        storage.create_user(User(int(user_id), username))
        L_user.append(int(user_id))
    return list_user()

def add_channel():
    channel = input("Select a name for the channel : ")
    id = input("Select an ID for the channel : ")
    members_input = input("Select members of this channel : ")
    members = members_input.split(",")
    for member in members:
        for user in storage.get_users():
            if member == user.name:
                members.append(user.id)
    if members == []:
        print("These users do not exist")
        return list_channel()
    elif int(main_user) not in members :
        print("You cannot create a group you are not part of !")
        return list_channel()
    else:
        new_channel = Channel(int(id), channel, members_id=[int(m) for m in members if m.isdigit()])
        storage.add_channel(new_channel)
        L_chan_id.append(int(id))
        L_chan_name.append(channel)
    return list_channel()


def add_message(channel_id):
    Text = input("Enter your text here : ")
    message_id = max(L_message_id) + 1
    L_message_id.append(message_id)
    message = Message(
        message_id,
        f"{datetime.today().year}-{datetime.today().month}-{datetime.today().day}",
        main_user,
        int(channel_id),
        Text
    )
    storage.add_message(message)
    return channel_message_list(channel_id)

#print("=== Login ===")
#print("\n")
#for user in storage.get_users():
#    idnom = str(user.id) + ". " + user.name
#    print(idnom)
#main_user = int(input("Login : "))
menu_principal()