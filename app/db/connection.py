import asyncpg
from pgvector.asyncpg import register_vector

from app.config import settings


async def _init_connection(conn: asyncpg.Connection) -> None:
    await register_vector(conn, schema="extensions")


async def create_db_pool() -> asyncpg.Pool:
    return await asyncpg.create_pool(
        dsn=settings.database_url.get_secret_value(),
        min_size=1,
        max_size=5,
        statement_cache_size=0,
        init=_init_connection,
    )
