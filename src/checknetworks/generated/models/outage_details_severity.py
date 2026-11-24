from typing import Literal

OutageDetailsSeverity = Literal['Critical', 'High', 'Intermediate', 'Low', 'Minor', 'Moderate', 'Severe']

OUTAGE_DETAILS_SEVERITY_VALUES: set[OutageDetailsSeverity] = { 'Critical', 'High', 'Intermediate', 'Low', 'Minor', 'Moderate', 'Severe',  }

def check_outage_details_severity(value: str) -> OutageDetailsSeverity:
    if value in OUTAGE_DETAILS_SEVERITY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OUTAGE_DETAILS_SEVERITY_VALUES!r}")
