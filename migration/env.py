from logging.config import fileConfig
from sqlalchemy import create_engine
from alembic import context
import sys
import os

sys.path.append(os.getcwd())


from app.db.session import Base
from app.models.organization import Organization
from app.models.phone import Phone
from app.models.building import Building
from app.models.activity import Activity

config = context.config
fileConfig(config.config_file_name)

target_metadata = Base.metadata

def run_migrations_online():
    connectable = create_engine(os.getenv('DATABASE_URL'))
    
    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True
        )

        with context.begin_transaction():
            context.run_migrations()

run_migrations_online()