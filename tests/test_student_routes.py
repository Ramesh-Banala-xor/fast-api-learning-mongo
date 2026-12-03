import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

from bson import ObjectId

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))

import main
from models import StudentUpdate


class FakeCursor:
    def __init__(self, documents):
        self.documents = documents

    async def to_list(self, length):
        return self.documents[:length]


class FakeCollection:
    def __init__(self, documents):
        self.documents = documents

    def find(self):
        return FakeCursor(self.documents)

    async def find_one(self, query):
        return next(
            (
                document
                for document in self.documents
                if all(document.get(key) == value for key, value in query.items())
            ),
            None,
        )

    async def update_one(self, query, update):
        document = await self.find_one(query)
        if document is None:
            return SimpleNamespace(matched_count=0)

        document.update(update["$set"])
        return SimpleNamespace(matched_count=1)

    async def delete_one(self, query):
        document = await self.find_one(query)
        if document is None:
            return SimpleNamespace(deleted_count=0)

        self.documents.remove(document)
        return SimpleNamespace(deleted_count=1)


class StudentRouteTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.student_id = ObjectId()
        self.student = {
            "_id": self.student_id,
            "name": "Ada",
            "age": 20,
            "course": "Math",
        }
        self.second_student = {
            "_id": ObjectId(),
            "name": "Grace",
            "age": 21,
            "course": "Science",
        }
        collection = FakeCollection([self.student, self.second_student])
        self.request = SimpleNamespace(
            app=SimpleNamespace(
                state=SimpleNamespace(student_collection=collection)
            )
        )
        self.collection = collection

    async def test_list_returns_every_student(self):
        students = await main.get_students(self.request)

        self.assertEqual(
            [student["id"] for student in students],
            [str(self.student_id), str(self.second_student["_id"])],
        )

    async def test_get_returns_student_by_id(self):
        student = await main.get_student(str(self.student_id), self.request)

        self.assertEqual(student["id"], str(self.student_id))

    async def test_update_changes_student(self):
        student = await main.update_student(
            str(self.student_id),
            StudentUpdate(name="Ada Lovelace"),
            self.request,
        )

        self.assertEqual(student["name"], "Ada Lovelace")
        self.assertEqual(self.student["name"], "Ada Lovelace")

    async def test_delete_removes_student(self):
        result = await main.delete_student(str(self.student_id), self.request)

        self.assertEqual(result["message"], "Student deleted successfully")
        self.assertNotIn(self.student, self.collection.documents)


if __name__ == "__main__":
    unittest.main()
