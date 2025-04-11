# Name:  AppPostgres  devices.py
# Updated: 2023-05-30
#
# https://magicstack.github.io/asyncpg/current/
# https://github.com/MagicStack/asyncpg

import asyncio
import asyncpg

async def read(p_conn):
    l_values = await p_conn.fetch(
        'SELECT * FROM devices WHERE id = $1', 10,
        )

### END DBK
