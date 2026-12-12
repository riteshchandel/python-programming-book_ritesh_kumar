import json

class ConfigurationError(Exception):
    """The application's configuration cannot be used."""

def load_config(text):
    try:
        cfg = json.loads(text)
    except json.JSONDecodeError as e:
        raise ConfigurationError("not valid JSON") from e
    if "port" not in cfg:
        raise ConfigurationError("'port' setting is missing")
    return cfg

for text in ['{"port": 8080}', '{"port": 80,}', '{"host": "x"}']:
    try:
        print(load_config(text))
    except ConfigurationError as e:
        cause = e.__cause__
        detail = f" (cause: {cause.msg})" if cause else ""
        print(f"ConfigurationError: {e}{detail}")
