#!/usr/bin/env python3
# Name:  AppMain.py
# Updated: 2023-06-03

# https://guicommits.com/effective-python-async-like-a-pro/

import asyncio
import contextvars
import time

import logging
import logging.config
from Utils import setup_logging  # Configure logging system.

from AppOmada import appOmada
from AppPostgres import appPostgres
from AppWeb import appWeb
from config.settings import config

logger = logging.getLogger('appMain')

def render_goodbye():
    # The address of the currently handled client can be accessed without passing it explicitly to this function.
    #client_addr = client_addr_var.get()
    #return f'Good bye, client @ {client_addr}\n'.encode()
    return 'xxx'

class AsyncApp():

    def __init__():
        Loop = asyncio.get_event_loop()

async def runAppOmada(p_config):
    """ This gathers the omada configuration data from the omada controller software.
    """
    logger.info(f"Starting Omada API App {time.strftime('%X')}")
    await appOmada.run(p_config)
    #render_goodbye()

async def runAppPostgres(p_config):
    """ This starts the database connection.
    """
    logger.info(f"Starting Postgres App {time.strftime('%X')}")
    await appPostgres.run(p_config)
    render_goodbye()

async def runAppWeb(p_config):
    """ This starts up a web server that will allows us to observe and modify the omada configuration data.
    """
    logger.info(f"Starting AppWeb Server now {time.strftime('%X')}")
    await appWeb.run(p_config)
    render_goodbye()

async def my_main(p_config):
    """ Run all concurrently.
    """

    data_web = asyncio.create_task(runAppWeb(p_config), name='AppWeb')
    background_tasks.add(data_web)
    data_postgres = asyncio.create_task(runAppPostgres(p_config), name='AppPg')
    background_tasks.add(data_postgres)
    data_omada_ctlr = asyncio.create_task(runAppOmada(p_config), name='AppOmada')
    background_tasks.add(data_omada_ctlr)
    logger.info(f"Started at {time.strftime('%X')}")
    await data_web
    await data_postgres
    await data_omada_ctlr
    logger.info(f"Stopped at {time.strftime('%X')}")

def main_app() -> None:
    import sys
    assert sys.version_info >= (3, 7), "Script requires Python 3.7+."

    logger.info(f"appMain.main_app() starting at {time.strftime('%X')}")
    l_config = config
    logger.debug(f"Config: {l_config}")

    asyncio.run(my_main(config))

if __name__ == '__main__':
    """ This runs the Omada manipulations and the web access as co-routines.
    """
    client_addr_var = contextvars.ContextVar('client_addr')
    background_tasks = set()
    main_app()

### END DBK
