from typing import Dict, Any

import sqlalchemy
import uvicorn
from fastapi import FastAPI
from pymongo import MongoClient
from sqlalchemy.dialects.postgresql import psycopg2
from starlette import status
from starlette.responses import Response
from bson.objectid import ObjectId
from sqlalchemy import create_engine
import psycopg2



app = FastAPI()

@app.post('/add_document')
def add_document(database: str, collection: str, document: Dict[str, Any]):
    client = MongoClient('mongodb://nraboy:password1234@localhost:27017/')
    client[database][collection].insert_one(document)
    return Response(status_code=status.HTTP_201_CREATED)



@app.post('/get_document')
def get_document(database: str, collection: str, document_id: str):
    client = MongoClient('mongodb://nraboy:password1234@localhost:27017/')
    if client[database][collection].find_one({"_id": ObjectId(document_id)}, {"_id": False}) is None:
        return Response(status_code=status.HTTP_404_NOT_FOUND)
    return client[database][collection].find_one({"_id": ObjectId(document_id)}, {"_id": False})



def main():
    #uvicorn.run(app, host="0.0.0.0", port=8000)
    engine = create_engine('postgresql+psycopg2://user:password@hostname/database_name')
    conn_string = "host='localhost' dbname='metadata_db' user='yali' password='password'"
    conn = psycopg2.connect(conn_string)
    print(conn.status)

    # Create the Metadata Object
    metadata_obj = sqlalchemy.MetaData()

    # Define the profile table

    # database name
    profile = sqlalchemy.Table(
        'profile',
        metadata_obj,
        sqlalchemy.Column('email', sqlalchemy.String, primary_key=True),
        sqlalchemy.Column('name', sqlalchemy.String),
        sqlalchemy.Column('contact', sqlalchemy.Integer),
    )

    # Create the profile table
    metadata_obj.create_all(engine)


if __name__ == '__main__':
    main()
