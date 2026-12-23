import pytest
from sqlalchemy import create_engine
from sqlalchemy.engine.url import make_url

from src.database import to_sync_url


@pytest.mark.parametrize(
    "async_url, expected_driver",
    [
        ("postgresql+asyncpg://user:p%40ss@db:5432/sweepstake", "psycopg2"),
        ("postgresql://user:p%40ss@db:5432/sweepstake", "psycopg2"),
        ("sqlite+aiosqlite:///sweepstake.db", "pysqlite"),
    ],
)
def test_to_sync_url_uses_installed_driver(async_url, expected_driver):
    url = make_url(async_url)
    sync_url = to_sync_url(url)

    # create_engine imports the DBAPI, so this fails if the driver isn't installed.
    assert create_engine(sync_url).driver == expected_driver
    assert (sync_url.password, sync_url.host, sync_url.database) == (url.password, url.host, url.database)
