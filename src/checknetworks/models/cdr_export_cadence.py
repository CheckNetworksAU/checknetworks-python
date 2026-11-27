from typing import Literal

CdrExportCadence = Literal['daily', 'monthly']

CDR_EXPORT_CADENCE_VALUES: set[CdrExportCadence] = { 'daily', 'monthly',  }

def check_cdr_export_cadence(value: str) -> CdrExportCadence:
    if value in CDR_EXPORT_CADENCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CDR_EXPORT_CADENCE_VALUES!r}")
