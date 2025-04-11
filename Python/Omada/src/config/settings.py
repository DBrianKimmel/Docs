# Name:  config  settings.py
# Updated: 2023-06-18

import pathlib
import yaml
from _typeshed import FileDescriptorOrPath

BASE_DIR = pathlib.Path(__file__).parent.parent
config_path = BASE_DIR / 'config' / 'OmadaApp.yaml'

def get_config(path: FileDescriptorOrPath) -> dict:
    with open(path) as f:
        config = yaml.safe_load(f)
    return config

config = get_config(config_path)

### END DBK
