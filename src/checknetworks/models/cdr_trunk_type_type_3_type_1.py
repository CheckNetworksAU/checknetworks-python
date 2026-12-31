from typing import Literal

CdrTrunkTypeType3Type1 = Literal['residentialLine', 'teamsDirectRouting', 'trunk', 'voiceApplication']

CDR_TRUNK_TYPE_TYPE_3_TYPE_1_VALUES: set[CdrTrunkTypeType3Type1] = { 'residentialLine', 'teamsDirectRouting', 'trunk', 'voiceApplication',  }

def check_cdr_trunk_type_type_3_type_1(value: str) -> CdrTrunkTypeType3Type1:
    if value in CDR_TRUNK_TYPE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CDR_TRUNK_TYPE_TYPE_3_TYPE_1_VALUES!r}")
