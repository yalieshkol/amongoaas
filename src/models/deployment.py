from datetime import datetime

from pydantic import BaseModel, Field

from src import config


class Deployment(BaseModel):
    db_name: str
    status: str = Field(default=config.CREATED_STATUS)
    username: str
    creation_time: datetime = Field(default_factory=datetime.now)