from typing import Literal

Schema3InstallationWorkforce = Literal['NBN Co Install', 'NBN Co Install End User', 'RSP Install', 'RSP Install End User']

SCHEMA_3_INSTALLATION_WORKFORCE_VALUES: set[Schema3InstallationWorkforce] = { 'NBN Co Install', 'NBN Co Install End User', 'RSP Install', 'RSP Install End User',  }

def check_schema_3_installation_workforce(value: str) -> Schema3InstallationWorkforce:
    if value in SCHEMA_3_INSTALLATION_WORKFORCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SCHEMA_3_INSTALLATION_WORKFORCE_VALUES!r}")
