# Name:  Utils  setup_logging.py
# Updated: 2023-05-31

import logging
import logging.config

FORMAT = '%(asctime)-23s %(levelname)-6s %(module)-14s %(lineno)-5d %(name)-23s %(message)s'
LOGFILE = './omada.log'
CONFIGFILE = 'config/loggers.yaml'
LOGLEVEL = 'DEBUG'

DICT = {
    "version": 1,
    "root": {
        "handlers": ["file"],
        "level": LOGLEVEL
    },
    "handlers": {
        "console": {
            "formatter": "std_out",
            "class": "logging.StreamHandler",
            "level": LOGLEVEL
        },
        "file": {
            "formatter": "std_out",
            "class": "logging.FileHandler",
            "level": LOGLEVEL,
            "mode": "w",
            "filename": LOGFILE
        }
    },
    "formatters": {
        "std_out": {
            "format": FORMAT,
        }
    },
}


logging.config.dictConfig(DICT)
#logging.config.fileConfig('config/loggers.yaml') # Requires an init style config file

# create logger
#logger = logging.getLogger(__name__)
#logger.setLevel(logging.DEBUG)

# create console handler and set level to debug
#consoleHandler = logging.StreamHandler()
#consoleHandler.setLevel(logging.DEBUG)

# create formatter
#formatter = logging.Formatter(FORMAT)

# add formatter to ch
#consoleHandler.setFormatter(formatter)

# add ch to logger
#logger.addHandler(consoleHandler)

# 'application' code
# logger.debug('debug message')
# logger.info('info message')
# logger.warning('warn message')
# logger.error('error message')
# logger.critical('critical message')

### END DBK
