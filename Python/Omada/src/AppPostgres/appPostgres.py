# Name:  AppPostgres  appPostgres.py
# Updated: 2023-05-30
#
# https://github.com/MagicStack/asyncpg
# https://magicstack.github.io/asyncpg/current/

import time

import asyncio
import asyncpg

import logging
logger = logging.getLogger('appPostgres')
logger.info('Importing appPostgres now.')


async def pg_context(app):
    conf = app['config']['postgres']
    engine = await aiopg.sa.create_engine(
        database=conf['database'],
        user=conf['user'],
        password=conf['password'],
        host=conf['host'],
        port=conf['port'],
        minsize=conf['minsize'],
        maxsize=conf['maxsize'],
    )
    app['db'] = engine

    yield

    app['db'].close()
    await app['db'].wait_closed()

async def run(p_config):
    logger.info(f"Running appPostgres module now. {time.strftime('%X')}")
    logger.debug(f"Config: {p_config}")
    l_database = p_config['postgres']['database']
    l_user = p_config['postgres']['user']
    l_password = p_config['postgres']['password']
    l_host = p_config['postgres']['host']
    # app = web.Application()
    # setup_routes(app)
    # app['config'] = config
    # web.run_app(app)

    conn = await asyncpg.connect(user=l_user, password=l_password,
                                 database=l_database, host=l_host)
    # values = await conn.fetch(
    #     'SELECT * FROM mytable WHERE id = $1',
    #     10,
    # )
    #await conn.close()

### END DBK
