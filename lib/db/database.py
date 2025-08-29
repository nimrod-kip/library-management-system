from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base




engine = create_engine("sqlite:///library.db")
Session = sessionmaker(bind=engine)
Base = declarative_base()

def init_db():
    from . import models
    Base.metadata.create_all(engine)



def get_session():
    return Session()