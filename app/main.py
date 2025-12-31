import uvicorn 
from api.server import app 
from db.connect_to_db import DBConnection

if __name__ == "__main__":
    DBConnection.connect_client()
    uvicorn.run(app, host="localhost", port=5000)