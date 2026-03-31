import os
from datetime import datetime
from classes import User, Channel, Message
import time
from local_storage import LocalStorage
from remote_storage import RemoteStorage

class UserInterface:
    # N'oubliez pas de typer vos variables
    def __init__(self, storage: LocalStorage | RemoteStorage):
        self.storage = storage

        # Préchargement des listes
        # Maintenir ces 3 listes en parallèle semble compliqué.
        # Il faut bien penser à les modifier en même temps et à
        # les garder triées dans le même sens.
        # En général on essaie de ne pas dupliquer l'informations :
        # la liste self.storage.get_users() est suffisante,
        # vous n'vaez pas besoin de stocker son retour dans
        # self.L_user, et vous pouvez facilement
        # retrouver les ids et names à partir d'elle
        self.L_user = [user for user in storage.get_users()]
        self.L_user_id = [user.id for user in storage.get_users()]
        self.L_user_name = [user.name for user in storage.get_users()]
        self.L_chan = [channel for channel in storage.get_channels()]
        self.L_chan_id = [channel.id for channel in storage.get_channels()]
        self.L_chan_name = [channel.name for channel in storage.get_channels()]
        self.L_message_id = [message.id for message in storage.get_messages()]

        self.main_user: int | None = None

    # --------------------------
    #   Interface elements
    # --------------------------

    def load_local_storage(self, filename):
        print(f"Chargement du stockage local depuis {filename}")

    def load_remote_storage(self, storage):
        print(f"Connexion au stockage distant via {storage.base_url}")
    
    def header(self):
        nom = self.L_user_name[self.L_user_id.index(self.main_user)]
        # C'est bien d'avoir ajouté des couleurs mais les codes ANSI
        # sont peu lisibles. Il vaut mieux créer des constantes
        # avec des noms clairs, afin de gagner en lisibilité.
        # Vous pouvez également utiliser une bibliothèque qui définit
        # déjà ces constantes pour vous, comme Colorama.
        print("\033[32m============= Messenger ===========\033[0m")
        print("\033[32m=== \033[33mLogged as\033[0m : "
              + str(self.main_user) + "." + f"\033[36m {nom} \033[0m\n")

    def login(self):
        os.system("clear")
        print("\033[32m=== Login ===\033[0m\n")
        for user in self.storage.get_users():
            print(str(user.id) + ". " + f"\033[36m {user.name}\033[0m")

        self.main_user = int(input("Login : "))
        return self.menu_principal()

    def menu_principal(self):
        os.system("clear")
        self.header()
        print("1. See users")
        print("2. See channels\n")
        print("x. Leave")

        choice = input("Select an option: ")

        if choice == "x":
            print("Bye!")
            return None
        elif choice == "1":
            return self.list_user()
        elif choice == "2":
            return self.list_channel()

    def list_user(self):
        os.system("clear")
        self.header()
        print("\033[35m === User list ===\033[0m\n")

        for user in self.storage.get_users():
            print(str(user.id) + ". " + f"\033[36m {user.name}\033[0m")

        print("\na. create users")
        print("d. Delete user (ne fonctionne qu'en local)")
        print("m. Main menu")
        print("x. Leave")

        choice = input("Enter a choice: ")

        if choice == "x":
            print("Bye")
            return None
        elif choice == "m":
            return self.menu_principal()
        elif choice == "a":
            return self.create_user()
        elif choice == "d":
            id = int(input("Select the ID of the user you want to delete : "))
            user = self.L_user[self.L_user_id.index(id)]
            self.storage.delete_user(user)
            return self.list_user()
        else:
            print("This option does not exist !")
            time.sleep(1)
            return self.list_user()

    def list_channel(self):
        os.system("clear")
        self.header()
        print("\033[35m === Channel list ===\033[0m\n")

        for channel in self.storage.get_channels():
            print(str(channel.id) + "." + f"\033[34m {channel.name}\033[0m")

        print("\na. create channel")
        print("d. Delete channel")
        print("m. Main menu")
        print("x. Leave")

        choice = input("Select an option : ")

        if choice == "x":
            print("Bye!")
            return None
        elif choice == "m":
            return self.menu_principal()
        elif choice == "a":
            return self.create_channel()
        elif choice == "d":
            id = int(input("Select the ID of the channel you want to delete : "))
            channel = self.L_chan[self.L_chan_id.index(id)]
            self.storage.delete_channel(channel)
            # Vous n'avez pas mis à jour les listes self.L_chan, self.L_chan_id,
            # self.L_chan_name
            return self.list_channel()
        else:
            return self.channel_message_list(choice)

    def channel_message_list(self, choice_chan: str):
        os.system("clear")
        self.header()
        print("\033[35m === Message list ===\033[0m\n")

        # Il vaut mieux définir une fonction get_channel_messages dans
        # LocalStorage comme vous l'avez fait pour RemoteStorage,
        # et gérer le filtrage à ce niveau.
        for message in self.storage.get_messages():
            if str(message.channel_id) == choice_chan:
                head = str(message.id) + ". " + "\033[33m Reçu à \033[0m" + str(message.reception_date[:16])
                txt = '           ' + str(message.sender_id) + ". " + \
                      f"\033[36m {self.storage.get_users()[self.L_user_id.index(message.sender_id)].name}\033[0m" \
                      + " : " + f"\033[32m {message.content}\033[0m"
                print(head)
                print(txt)
        print("\nr. Refresh channel")
        print("\ns. Send message")
        print("j. Join channel (ne fonctionne qu'en remote)")
        print("a. Add a user to this group")
        print("c. Channel List")
        print("m. Main menu")
        print("x. Leave")

        choice = input("Select a choice: ")

        if choice == "x":
            print("Bye")
            return None
        elif choice == "c":
            return self.list_channel()
        elif choice == "m":
            return self.menu_principal()
        elif choice == "s":
            return self.create_message(choice_chan)
        elif choice == "a":
            return self.add_user_to_channel(choice_chan)
        elif choice == "j":
            return self.join_channel(int(choice_chan), self.main_user)
        elif choice == "r":
            return self.channel_message_list(choice_chan)

    # N'oubliez pas de typer vos variables
    def join_channel(self, channel_id: int, login: int) -> None:
        # Vous n'avez pas défini cette fonction dans LocalStorage
        self.storage.join_channel(channel_id, login)
        return self.channel_message_list(channel_id)

    def add_user_to_channel(self, channel_id_str):
        chan_name = self.L_chan_name[self.L_chan_id.index(int(channel_id_str))]
        print("=== Add a user to " + channel_id_str + '. ' + chan_name + " ===\n")

        for user in self.storage.get_users():
            print(str(user.id) + ". " + user.name)

        user_id = input("Select the user to add: ")

        channels = self.storage.get_channels()
        channel = channels[self.L_chan_id.index(int(channel_id_str))]

        if int(user_id) in channel.members_id:
            print("This user is already in the channel")
        else:
            channel.members_id.append(int(user_id))

        return self.channel_message_list(channel_id_str)

    def create_user(self):
        username = input("Select usernames : ")

        if len(username.split(",")) > 1:
            L_username = [u.strip() for u in username.split(",")]
            # Il ne faut pas demander l'ID à l'utilisateur,
            # il doit être géré en interne du programme.
            # Pour LocalStorage c'est vous qui le définissez,
            # pour RemoteStorage c'est le serveur web qui le choisit
            # et vous le renvoie
            user_id = input("Select ID for users : ")
            L_userid = [int(i.strip()) for i in user_id.split(",")]

            for i in range(len(L_username)):
                if L_userid[i] in self.L_user_id:
                    print(str(L_userid[i]) + " is already taken")
                    return self.create_user()

                self.storage.create_user(User(L_userid[i], L_username[i]))
                # Vous avez oublié de modifier self.L_user
                self.L_user_id.append(L_userid[i])
                self.L_user_name.append(L_username[i])

        else:
            user_id = input("Select ID for user : ")
            if int(user_id) in self.L_user_id:
                print("This ID is already taken")
                return self.create_user()

            self.storage.create_user(User(int(user_id), username))
            self.L_user_id.append(int(user_id))
            # Vous avez oublié de modifier self.L_user_name et self.L_user

        return self.list_user()

    def create_channel(self):
        for user in self.storage.get_users():
            print(str(user.id) + ". " + user.name)
        channel = input("Select a name for the channel : ")
        id = input("Select an ID for the channel : ")
        members_input = input("Select members of this channel : ")
        members = members_input.split(",")
        for member in members:
            for user in self.storage.get_users():
                if member == user.name:
                    members.append(user.id)
        new_channel = Channel(int(id), channel, members_id=[int(m) for m in members if m.isdigit()])
        self.storage.create_channel(new_channel)
        # Vous n'avez pas modifié self.L_chan
        self.L_chan_id.append(int(id))
        self.L_chan_name.append(channel)

        return self.list_channel()

    def create_message(self, channel_id):
        text = input("Enter your text here : ")
        message_id = max(self.L_message_id) + 1
        # Dans le cas du RemoteStorage, c'est le serveur qui choisit
        # cet id et vous le renvoie. Cette valeur n'est donc
        # pas forcément la bonne, notamment si quelqu'un d'autre a envoyé
        # des messages depuis le lancement de votre programme
        self.L_message_id.append(message_id)

        message = Message(
            message_id,
            f"{datetime.today()}",
            self.main_user,
            int(channel_id),
            text
        )

        self.storage.create_message(message)
        return self.channel_message_list(channel_id)
