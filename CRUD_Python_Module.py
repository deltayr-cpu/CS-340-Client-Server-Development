# CRUD Python Module for the Animal Shelter MongoDB Database

from pymongo import MongoClient


class AnimalShelter(object):
    """CRUD operations for the Animal collection in MongoDB."""

    def __init__(self, username, password):
        # Connection variables
        HOST = "localhost"
        PORT = 27017
        DB = "aac"
        COL = "animals"

        # Initialize the MongoDB connection using supplied credentials.
        self.client = MongoClient(
            "mongodb://%s:%s@%s:%d" % (username, password, HOST, PORT)
        )

        self.database = self.client[DB]
        self.collection = self.database[COL]

    # Return the next available record number for a new document.
    def get_next_record_number(self):
        try:
            last_record = self.collection.find_one(
                sort=[("rec_num", -1)]
            )

            if last_record and "rec_num" in last_record:
                return last_record["rec_num"] + 1

            return 1

        except Exception as error:
            print("Unable to determine the next record number:", error)
            return None

    # Insert a document into the animals collection.
    def create(self, data):
        if not isinstance(data, dict) or not data:
            return False

        try:
            # Add a record number when one was not provided.
            if "rec_num" not in data:
                next_record_number = self.get_next_record_number()

                if next_record_number is None:
                    return False

                data["rec_num"] = next_record_number

            self.collection.insert_one(data)
            return True

        except Exception as error:
            print("Document could not be created:", error)
            return False

    # Query documents from the animals collection.
    def read(self, query):
        if not isinstance(query, dict):
            return []

        try:
            # Find all documents matching the query.
            cursor = self.collection.find(query)
            return list(cursor)

        except Exception as error:
            print("Documents could not be retrieved:", error)
            return []

    # Update documents in the animals collection.
    def update(self, query, new_values):
        if not isinstance(query, dict) or not isinstance(new_values, dict):
            return 0

        try:
            # Update all documents matching the query.
            result = self.collection.update_many(
                query,
                {"$set": new_values}
            )

            # Return the number of documents that were modified.
            return result.modified_count

        except Exception as error:
            print("Documents could not be updated:", error)
            return 0
        
    # Delete documents from the animals collection.
    def delete(self, query):
        if not isinstance(query, dict):
            return 0

        try:
            # Delete all documents matching the query.
            result = self.collection.delete_many(query)

            # Return the number of documents that were deleted.
            return result.deleted_count

        except Exception as error:
            print("Documents could not be deleted:", error)
            return 0