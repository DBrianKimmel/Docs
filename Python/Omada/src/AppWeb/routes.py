# Name:  AppWeb  routes.py
# Updated: 2023-06-17

import pathlib
from aiohttp import web
from AppWeb.views import index, poll, results, vote

import logging
logger = logging.getLogger('appWeb')
logger.info("Importing routes now.")

PROJECT_ROOT = pathlib.Path(__file__).parent

def setup_static_routes(app):
    app.router.add_static('/static/',
                          path=PROJECT_ROOT / 'static',
                          name='static')

def setup_routes(app):
    logger.info("Setting up routes now.")
    app.router.add_get('/', index)
    app.router.add_get('/poll/{question_id}', poll, name='poll')
    app.router.add_get('/poll/{question_id}/results', results, name='results')
    app.router.add_post('/poll/{question_id}/vote', vote, name='vote')
    setup_static_routes(app)

### END DBK
