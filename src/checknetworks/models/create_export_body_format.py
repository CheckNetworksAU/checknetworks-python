from typing import Literal

CreateExportBodyFormat = Literal['csv', 'ndjson']

CREATE_EXPORT_BODY_FORMAT_VALUES: set[CreateExportBodyFormat] = { 'csv', 'ndjson',  }

def check_create_export_body_format(value: str) -> CreateExportBodyFormat:
    if value in CREATE_EXPORT_BODY_FORMAT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_EXPORT_BODY_FORMAT_VALUES!r}")
