import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

test_engine = create_engine(
    settings.TEST_DATABASE_URL,
    pool_pre_ping= True
)

TestingSessionLocal = sessionmaker(
    bind= test_engine,
    autoflush=False,
    expire_on_commit=False,
    join_transaction_mode = "create_savepoint"
)

@pytest.fixture
def db_session():

    connection = test_engine.connect()

    transaction = connection.begin()

    session = TestingSessionLocal(bind=connection)

    try:
        yield session

    finally:
        session.close()
        transaction.rollback()
        connection.close()