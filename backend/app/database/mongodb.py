
import os
import logging

from pymongo import MongoClient
from pymongo.server_api import ServerApi
from pymongo.errors import PyMongoError, ConnectionFailure
from dotenv import load_dotenv

load_dotenv()


# LOGGING
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# DATABASE CONFIGURATION
MONGODB_URL = os.getenv("MONGODB_URL")
MONGODB_DATABASE = os.getenv("MONGODB_DATABASE")


# GLOBAL DATABASE VARIABLES
client = None
database = None


# DATABASE CONNECTION
def connect_mongodb():

    global client, database

    try:

        if not MONGODB_URL or not MONGODB_DATABASE:
            raise ValueError("MongoDB environment variables are missing")
        
        client = MongoClient(MONGODB_URL,server_api=ServerApi("1"),serverSelectionTimeoutMS=5000)
        client.admin.command("ping")
        database = client[MONGODB_DATABASE]
        logger.info("MongoDB connected successfully!")

    except (PyMongoError, ValueError) as error:
        logger.error(f"MongoDB connection failed: {error}")
        if client is not None:
            client.close()

        client = None
        database = None
        raise ConnectionFailure("Unable to connect to MongoDB") from error







# CLOSE DATABASE CONNECTION
def close_mongodb():
    global client, database
    try:
        if client is not None:
            client.close()
            logger.info("MongoDB connection closed!")

    finally:
        client = None
        database = None






# GET COLLECTION
def get_collection(collection_name: str):
    if database is None:
        raise RuntimeError("MongoDB is not connected")

    return database[collection_name]






# CREATE DOCUMENT
def insert_document(collection_name: str, document: dict):
    try:
        collection = get_collection(collection_name)
        result = collection.insert_one(document)
        return str(result.inserted_id)

    except PyMongoError as error:
        logger.error(f"Document insertion failed: {error}")
        raise








# READ ONE DOCUMENT
def find_document(collection_name: str, query: dict):
    try:
        collection = get_collection(collection_name)
        result = collection.find_one(query)
        return result

    except PyMongoError as error:
        logger.error(f"Document retrieval failed: {error}")
        raise











# READ ALL DOCUMENTS
def find_documents(collection_name: str, query: dict):

    try:

        collection = get_collection(collection_name)
        result = collection.find(query)
        return list(result)

    except PyMongoError as error:
        logger.error(f"Documents retrieval failed: {error}")
        raise












# UPDATE DOCUMENT
def update_document(collection_name: str, query: dict, update_data: dict):

    try:

        collection = get_collection(collection_name)
        result = collection.update_one(query,{"$set": update_data})
        return result.matched_count

    except PyMongoError as error:
        logger.error(f"Document update failed: {error}")
        raise


# DELETE DOCUMENT
def delete_document(collection_name: str, query: dict):

    try:

        collection = get_collection(collection_name)
        result = collection.delete_one(query)
        return result.deleted_count

    except PyMongoError as error:

        logger.error(f"Document deletion failed: {error}")

        raise
