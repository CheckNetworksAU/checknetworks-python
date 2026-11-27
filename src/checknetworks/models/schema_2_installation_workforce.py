from typing import Literal

Schema2InstallationWorkforce = Literal['NBN Co Install', 'NBN Co Install End User']

SCHEMA_2_INSTALLATION_WORKFORCE_VALUES: set[Schema2InstallationWorkforce] = { 'NBN Co Install', 'NBN Co Install End User',  }

def check_schema_2_installation_workforce(value: str) -> Schema2InstallationWorkforce:
    if value in SCHEMA_2_INSTALLATION_WORKFORCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SCHEMA_2_INSTALLATION_WORKFORCE_VALUES!r}")
