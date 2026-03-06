import logging

from sqlalchemy import create_engine

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
LOGGER = logging.getLogger(__name__)

def get_db_engine():
    return create_engine('postgresql://{}:{}@{}/{}'.format('yali', 'password', 'postgres:5432', 'metadata_db'))

while True:
    try:
        db_engine = get_db_engine().connect()
        if db_engine:
            break
    except Exception as e:
        LOGGER.warning(f"++++  Retrying connection to the server because of the issue {str(e)}++++")