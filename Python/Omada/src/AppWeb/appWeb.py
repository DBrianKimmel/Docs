# Name:  AppWeb  appWeb.py
# Updated: 2023-05-30

# https://demos.aiohttp.org/en/latest/tutorial.html
# https://github.com/aio-libs/aiohttp-demos/tree/master/demos/polls/

# https: // support.stackpath.com/hc/en-us/articles/360022987711-Edge-Computing-Building-a-Containerized-Python-Web-App-Using-Flask

import time

from aiohttp import web
import aiohttp_jinja2
import jinja2

from AppWeb.routes import setup_routes
from AppWeb.middlewares import setup_middlewares

import logging
logger = logging.getLogger('appWeb')
logger.info('Importing appWeb now.')

async def index(request):
    return web.Response(text='Hello Aiohttp!')


async def run(p_config):
    """ This will read all the data it can from the omada controller.
    """
    logger.info(f"Running appWeb module at {time.strftime('%X')}")
    app = web.Application()
    app['config'] = p_config

    # setup Jinja2 template renderer
    aiohttp_jinja2.setup(app, loader=jinja2.PackageLoader('AppWeb', 'templates'))

    logger.debug(f"Config: {app['config']['web']}")
    setup_routes(app)
    setup_middlewares(app)
    web.run_app(app)

### END DBK
