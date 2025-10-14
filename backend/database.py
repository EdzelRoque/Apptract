from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
# from sqlalchemy_utils import database_exists, create_database
from local_settings import credentials as settings
from sqlalchemy.ext.declarative import declarative_base


# create engine
def get_engine(user, password, host, port, db):
    url = f"postgresql://{user}:{password}@{host}:{port}/{db}"
    # if not database_exists(url):
    #     create_database(url)
    engine = create_engine(url, pool_size=50, echo=False)
    return engine

# def get_engine_from_settings():
#     keys = ['pguser', 'pgpassword', 'pghost', 'pgport', 'pgdb']
#     # checks if each of the 'keys' above exist as a key in our settings dictionary
#     if not all(key in keys for key in settings.keys()) :
#         raise Exception('Bad config file')
    
#     return get_engine(settings['pguser'], 
#                     settings['pgpassword'], 
#                     settings['pghost'],
#                     settings['pgport'],
#                     settings['pgdb'])

engine = get_engine(settings['pguser'], 
                    settings['pgpassword'], 
                    settings['pghost'],
                    settings['pgport'],
                    settings['pgdb'])

# create session
# def get_session():
#     engine = get_engine_from_settings()
#     session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
#     return session                          # returns a function !

session_local = sessionmaker(autocommit=False, autoflush=False, bind=engine)               # session_local now becomes a function

# create base
Base = declarative_base()

def get_db():                               # initializes our session, which we can utilize this function to perform all our actions to our database!
    db = session_local()
    try:
        yield db
    finally:
        db.close()

def create_table():
    Base.metadata.create_all(bind=engine)







# DATABASE_URL = os.getenv(
#     "DATABASE_URL",
#     "postgresql://postgres:Stevens092305@localhost:5432/Apptract"
# )

# URL_DATABASE='postgresql://postgres:Stevens092305@localhost:5432/Apptract'

# engine = create_engine(
#     DATABASE_URL,
#     echo=True,
# )

# SessionLocal = sessionmaker(
#     autocommit=False, autoflush=False, bind=engine)

# Base = declarative_base