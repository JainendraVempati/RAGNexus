from backend.app.database.mongodb import check_mongodb_connection


def test_mongodb_connection():
    result = check_mongodb_connection()

    assert result is True, "MongoDB connection failed!"
    print("MongoDB connected successfully!")