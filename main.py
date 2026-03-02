from dataclasses import dataclass

from sqlalchemy import create_engine


@dataclass
class Config:
    db_url: str = "sqlite:///sqlite.db"


config = Config()

"""
1. create engine
There is function "create_engine" from core part.
The start of any SQLAlchemy application is an object called the Engine. Providing both a factory as well as a holding space called a connection pool for these database connections. The engine is typically a global object created just once for a particular database server, and is configured using a URL string

the URL string describe how it should connect to the database host or backend.
The URL typically looks lile

dialect+driver://username:password@host:port/database

Where SQLAlchemy dialect, a name such as sqlite, mysql, postgresql, oracle, or mssql. The drivername is the name of the DBAPI to be used to connect to the database using all lowercase letters. If not specified, a “default” DBAPI will be imported if available

in case SQLite db i dont need to specify the driver, using the Python built-in module sqlite3 by default.
Also sqlite has simlplified func, so i dont need to directly put user,host and pass. 
"""
engine = create_engine(url=config.db_url)

"""
2.Base class
"""

def init():
    pass


if __name__ == "__main__":
    pass
