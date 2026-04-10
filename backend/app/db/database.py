from sqlmodel import create_engine, SQLModel, Session

sqllite_url = "sqlite:///./gatekeeper.db"
engine = create_engine(sqllite_url, echo=False)

def init_db():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session

