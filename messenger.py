from datetime import datetime
import json
import os
import argparse
from user_interface import UserInterface

from classes import User, Channel, Message
from local_storage import LocalStorage
from remote_storage import RemoteStorage

import argparse

def load_local_storage(filename):
    print(f"Chargement du stockage local depuis {filename}")

def load_remote_storage(storage):
    print(f"Connexion au stockage distant via {storage.base_url}")

parser = argparse.ArgumentParser(description="Storage messenger")

parser.add_argument(
    "--filename",
    type=str,
    help="Nom du fichier JSON pour le stockage local"
)

parser.add_argument(
    "--url",
    type=str,
    help="URL du serveur pour le stockage distant"
)

args = parser.parse_args()

# Choix du mode
if args.filename:
    storage = LocalStorage(args.filename)
    load_local_storage(storage)

elif args.url:
    storage = RemoteStorage(args.url)
    load_remote_storage(storage)

else:
    print("Aucun argument fourni. Utilisez --filename ou --url.")


#Json_name = "server.json"
#storage = LocalStorage(Json_name)

#storage = RemoteStorage("https://groupe5-python-mines.fr")


User_Interface = UserInterface(storage)
User_Interface.login()