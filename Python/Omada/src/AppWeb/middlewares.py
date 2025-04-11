# Name:  middlewares.py
# Updated:  2023-06-06

"""
Middlewares are stacked around every web-handler.
They are called before the handler for a pre-processing request.
After getting a response back, they are used for post-processing the given response.

A common use of middlewares is to implement custom error pages.
Example from Middlewares documentation will render 404 errors using a JSON response, as might be appropriate for a REST service.

Here we will create a little bit more complex middleware custom display pages for 404 Not Found and 500 Internal Error.

Every middleware should accept two parameters, a request and a handler, and return the response.
Middleware itself is a coroutine that can modify either request or response:
"""

import aiohttp_jinja2
from aiohttp import web

import logging
logger = logging.getLogger('appWeb')
logger.info("Importing middlewares now.")

async def handle_404(request):
    return aiohttp_jinja2.render_template('404.html', request, {}, status=404)

async def handle_500(request):
    return aiohttp_jinja2.render_template('500.html', request, {}, status=500)

def create_error_middleware(overrides):
    @web.middleware
    async def error_middleware(request, handler):
        try:
            return await handler(request)
        except web.HTTPException as ex:
            override = overrides.get(ex.status)
            if override:
                return await override(request)
            raise
        except Exception:
            request.protocol.logger.exception("Error handling request")
            return await overrides[500](request)
    return error_middleware

def setup_middlewares(app):
    logger.info("Setting up middlewares now.")
    error_middleware = create_error_middleware({
        404: handle_404,
        500: handle_500
    })
    app.middlewares.append(error_middleware)

### END DBK
