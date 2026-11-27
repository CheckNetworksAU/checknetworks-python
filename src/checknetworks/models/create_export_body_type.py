from typing import Literal

CreateExportBodyType = Literal['cdrs', 'dataUsage', 'invoiceLines', 'sms']

CREATE_EXPORT_BODY_TYPE_VALUES: set[CreateExportBodyType] = { 'cdrs', 'dataUsage', 'invoiceLines', 'sms',  }

def check_create_export_body_type(value: str) -> CreateExportBodyType:
    if value in CREATE_EXPORT_BODY_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_EXPORT_BODY_TYPE_VALUES!r}")
