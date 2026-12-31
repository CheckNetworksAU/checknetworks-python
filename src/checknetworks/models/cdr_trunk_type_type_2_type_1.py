from typing import Literal

CdrTrunkTypeType2Type1 = Literal['residentialLine', 'teamsDirectRouting', 'trunk', 'voiceApplication']

CDR_TRUNK_TYPE_TYPE_2_TYPE_1_VALUES: set[CdrTrunkTypeType2Type1] = { 'residentialLine', 'teamsDirectRouting', 'trunk', 'voiceApplication',  }

def check_cdr_trunk_type_type_2_type_1(value: str) -> CdrTrunkTypeType2Type1:
    if value in CDR_TRUNK_TYPE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CDR_TRUNK_TYPE_TYPE_2_TYPE_1_VALUES!r}")
