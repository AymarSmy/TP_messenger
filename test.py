import os
import classes
import remote_storage
import local_storage
storage = {}
L_user = [user.id for user in storage.get_users()]
L_user_name = [user.name for user in storage.get_users()]
L_chan_id = [channel.id for channel in storage.get_channels()]
L_chan_name = [channel.name for channel in storage.get_channels()]
L_message_id =[message.id for message in storage.get_messages()]

def header():
    nom = L_user_name[L_user.index(main_user)]
    print("\033[32m============= Messenger ===========\033[0m")
    print("\033[32m=== \033[33mLogged as\033[0m : " + str(main_user) + "." + f"\033[36m {nom} \033[0m")
    print('\n')

def menu_principal():
    os.system("cls")
    header()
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
    os.system("cls")
    header()
    print("\033[35m === User list ===\033[0m")
    print("\n")
    for user in storage.get_users():
        print(str(user.id) + ". " + f"\033[36m {user.name}\033[0m")
    print("\n")
    print("a. create users")
    print("m. Main menu")
    print("x. Leave")
    choice = input("Enter a choice and press <Enter>: ")
    if choice == "x":
        print("Bye")
        return None
    elif choice == "m":
        return menu_principal()
    elif choice == "a":
        return create_user()

def list_channel():
    os.system("cls")
    header()
    print("\033[35m === Channel list ===\033[0m")
    print("\n")
    for channel in storage.get_channels():
        print(str(channel.id) + "." + f"\033[34m {channel.name}\033[0m")
    print("\n")
    print("a. create channel")
    print("m. Main menu")
    print("x. Leave")
    choice_chan = input("Select a group: ")
    if choice_chan == "x":
        print("Bye !")
        return None
    elif choice_chan == "m":
        return menu_principal()
    elif choice_chan == "a":
        return create_channel()
    else:
        return channel_message_list(choice_chan)
    

def channel_message_list(choice_chan):
    os.system("cls")
    header()
    print("\033[35m === Message list ===\033[0m")
    print("\n")
    for message in storage.get_messages():
        if str(message.channel_id) == choice_chan:
            head = str(message.id) + ". " + "\033[33m Reçu à \033[0m" + str(message.reception_date[:16])
            txt = '           ' + str((message.sender_id)) + ". " + f"\033[36m {storage.get_users()[L_user.index(message.sender_id)].name}\033[0m" + " : " + f"\033[32m {message.content}\033[0m"
            print(head)
            print(txt)
    print('\n')
    print("s. Send message")
    print("j. Join channel")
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
        create_message(choice_chan)
    elif choice == "a":
        return add_user_to_channel(choice_chan)
    elif choice == "j":
        return join_channel(int(choice_chan), main_user)

def join_channel(channel_id:int, login:int):
    storage.join_channel(channel_id, login)
    return channel_message_list(channel_id)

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
        #storage._save()
    return channel_message_list(channel_id_str)



def create_user():
    username = input("Select usernames : ")
    if len(username.split(",")) > 1:
        L_username = [user.strip() for user in username.split(",")]
        user_id = input("Select ID for users : ")
        L_userid = [int(id.strip()) for id in user_id.split(",")]
        for i in range(len(L_username)):
            if L_userid[i] in L_user:
                print(str(L_userid[i]) + " is already taken as ID")
                return create_user()
            storage.create_user(User(L_userid[i], L_username[i]))
            L_user.append(L_userid[i])
            L_user_name.append(L_username[i])
    else:
        user_id = input("Select ID for user : ")
        if user_id in L_user:
            print("This ID is already taken")
            return create_user()
        storage.create_user(User(int(user_id), username))
        L_user.append(int(user_id))
    return list_user()

def create_channel():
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
    else:
        new_channel = Channel(int(id), channel, members_id=[int(m) for m in members if m.isdigit()])
        storage.create_channel(new_channel)
        L_chan_id.append(int(id))
        L_chan_name.append(channel)
    return list_channel()


def create_message(channel_id):
    Text = input("Enter your text here : ")
    message_id = max(L_message_id) + 1
    L_message_id.append(message_id)
    message = Message(
        message_id,
        f"{datetime.today()}",
        main_user,
        int(channel_id),
        Text
    )
    storage.create_message(message)
    return channel_message_list(channel_id)

print("\033[32m=== Login ===\033[0m")
print("\n")
for user in storage.get_users():
    print(str(user.id) + ". " + f"\033[36m {user.name}\033[0m")
main_user = int(input("Login : "))
menu_principal()

