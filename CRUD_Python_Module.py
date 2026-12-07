
# CS 340 Project One
# MongoDB CRUD Python Module - Create, Read, Update, and Delete Operations

from pymongo import MongoClient
from pymongo.errors import PyMongoError


class AnimalShelter(object):
    """Provides reusable CRUD operations for AAC animal records."""

    def __init__(self, username, password):
        """Initialize the MongoDB connection."""

        # Connect using the AAC database user.
        self.client = MongoClient(
            host="localhost",
            port=27017,
            username=username,
            password=password,
            authSource="admin",
            serverSelectionTimeoutMS=5000
        )

        # Select the AAC database and animals collection.
        self.database = self.client["aac"]
        self.collection = self.database["animals"]

    def create(self, data):
        """Insert one document and return True or False."""

        if not isinstance(data, dict) or not data:
            return False

        try:
            result = self.collection.insert_one(data)
            return bool(result.acknowledged)

        except PyMongoError as error:
            print(f"Create operation failed: {error}")
            return False

    def read(self, query):
        """Find matching documents and return them as a list."""

        if not isinstance(query, dict):
            return []

        try:
            # find() returns a cursor containing matching records.
            cursor = self.collection.find(query)

            # Convert the cursor to the required Python list.
            return list(cursor)

        except PyMongoError as error:
            print(f"Read operation failed: {error}")
            return []

    def update(self, query, updates):
        """Update matching records and return the number modified."""

        # Reject empty queries to prevent accidental bulk updates.
        if not isinstance(query, dict) or not query:
            return 0

        # Check for a valid MongoDB update document.
        if not isinstance(updates, dict) or not updates:
            return 0

        if not all(
            isinstance(key, str) and key.startswith("$")
            for key in updates
        ):
            return 0

        try:
            # Update documents matching the supplied query.
            result = self.collection.update_many(query, updates)

            # Return the number of documents actually modified.
            return result.modified_count

        except (PyMongoError, ValueError, TypeError) as error:
            print(f"Update operation failed: {error}")
            return 0

    def delete(self, query):
        """Delete matching records and return the number removed."""

        # Prevent accidental deletion of all records.
        if not isinstance(query, dict) or not query:
            return 0

        try:
            # Delete documents matching the supplied query.
            result = self.collection.delete_many(query)

            # Return the number of documents actually modified.
            return result.deleted_count

        except PyMongoError as error:
            print(f"Delete operation failed: {error}")
            return 0
