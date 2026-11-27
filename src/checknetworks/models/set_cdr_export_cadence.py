from typing import Literal

SetCdrExportCadence = Literal['daily', 'monthly']

SET_CDR_EXPORT_CADENCE_VALUES: set[SetCdrExportCadence] = { 'daily', 'monthly',  }

def check_set_cdr_export_cadence(value: str) -> SetCdrExportCadence:
    if value in SET_CDR_EXPORT_CADENCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SET_CDR_EXPORT_CADENCE_VALUES!r}")
