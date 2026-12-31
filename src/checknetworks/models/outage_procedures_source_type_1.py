from typing import Literal

OutageProceduresSourceType1 = Literal['link', 'template', 'upload']

OUTAGE_PROCEDURES_SOURCE_TYPE_1_VALUES: set[OutageProceduresSourceType1] = { 'link', 'template', 'upload',  }

def check_outage_procedures_source_type_1(value: str) -> OutageProceduresSourceType1:
    if value in OUTAGE_PROCEDURES_SOURCE_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OUTAGE_PROCEDURES_SOURCE_TYPE_1_VALUES!r}")
