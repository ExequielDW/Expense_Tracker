from pymongo import MongoClient
from decouple import config

db_client = MongoClient(config("RUTA"))
