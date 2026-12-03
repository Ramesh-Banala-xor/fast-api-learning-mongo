import os

from dotenv import load_dotenv
from pymongo import AsyncMongoClient
from contextlib import asynccontextmanager

load_dotenv()

MONGODB_URL = os.getenv("MONGODB_URL")


@asynccontextmanager
async def lifespan(app):

    client = AsyncMongoClient(MONGODB_URL)

    # Check whether MongoDB is accessible
    await client.admin.command("ping")

    print("MongoDB connected successfully!")

    # Get database
    database = client["student_db"]

    # Get collection
    student_collection = database["students"]

    # Make database available to the application
    app.state.student_collection = student_collection

    yield

    # Close database connection when app shuts down
    await client.close()