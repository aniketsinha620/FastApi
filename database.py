SQLALCHEMY_DATABASE_URI = 'sqlite:///todos.db'

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

# connection to the database
engine=create_engine(
    SQLALCHEMY_DATABASE_URI,
    connect_args={"check_same_thread": False}
    )

# session creator
SessionLocal=sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# obejct to interact with database
Base=declarative_base()