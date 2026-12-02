import os
from sqlalchemy import create_engine
from sqlalchemy.orm.session import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

databaseUrl = os.getenv("DATABASE_URL")

if databaseUrl:
    if databaseUrl.startswith("postgres://"):
        databaseUrl = databaseUrl.replace("postgres://", "postgresql+psycopg://", 1)
    elif databaseUrl.startswith("postgresql://"):
        databaseUrl = databaseUrl.replace("postgresql://", "postgresql+psycopg://", 1)
    engine = create_engine(databaseUrl, echo=True)
else:
    sqliteName = '../movies.sqlite'
    base_dir = os.path.dirname(os.path.realpath(__file__))
    databaseUrl = f"sqlite:///{os.path.abspath(os.path.join(base_dir, sqliteName))}"
    engine = create_engine(databaseUrl, echo=True)

Session = sessionmaker(bind=engine)
Base = declarative_base()