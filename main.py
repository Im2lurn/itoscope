from fastapi import FastAPI
from db import db  # Import db connection

app = FastAPI()

@app.get("/")
def home():
    return {"message": "ITOscope API is running"}

@app.get("/test-db")
def test_db():
    try:
        db.test_collection.insert_one({"test": "hello"})
        doc = db.test_collection.find_one({"test": "hello"})
        return {"status": "success", "document": str(doc)}
    except Exception as e:
        return {"status": "error", "message": str(e)}
