from sqlalchemy import URL, create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.core.config import settings

# create postgreql connection url uing environment settings  
# URL.create handles special characters in database credentials
database_url = URL.create(
    drivername="postgresql+psycopg",
    username=settings.DB_USER,
    password=settings.DB_PASSWORD,
    host=settings.DB_HOST,
    port=settings.DB_PORT,
    database=settings.DB_NAME
)


# initialize database engine and connection pool
engine = create_engine(
    database_url,
    pool_pre_ping=True,     # check connection health before reuse
    echo=False              # disable sql logging through engine echo
)


# configure connection factory used to create db sessions
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,            # disable automatic flushing before new query execution
    expire_on_commit=False      # save loaded models in memory after a db commit
)


# base class for all SQLAlchemy ORM models
# provides shared metadata for database table definitions and future schema migrations
class Base(DeclarativeBase):
    pass


# provide a database session as a FastAPI dependency
# create session for request endpoints and release resources finally even if exception occurs
def get_db():
    # create new db session
    db = SessionLocal()

    try:        
        yield db        # provide session to the request endpoint
    finally:
        db.close()      # close session and release pooled connections