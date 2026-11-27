from typing import Literal

SchemaInstallationWorkforce = Literal['NBN Co Install', 'NBN Co Install End User']

SCHEMA_INSTALLATION_WORKFORCE_VALUES: set[SchemaInstallationWorkforce] = { 'NBN Co Install', 'NBN Co Install End User',  }

def check_schema_installation_workforce(value: str) -> SchemaInstallationWorkforce:
    if value in SCHEMA_INSTALLATION_WORKFORCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SCHEMA_INSTALLATION_WORKFORCE_VALUES!r}")
