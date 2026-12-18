from typing import Literal

DidNumberTrunkTypeType1 = Literal['residentialLine', 'teamsDirectRouting', 'trunk']

DID_NUMBER_TRUNK_TYPE_TYPE_1_VALUES: set[DidNumberTrunkTypeType1] = { 'residentialLine', 'teamsDirectRouting', 'trunk',  }

def check_did_number_trunk_type_type_1(value: str) -> DidNumberTrunkTypeType1:
    if value in DID_NUMBER_TRUNK_TYPE_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DID_NUMBER_TRUNK_TYPE_TYPE_1_VALUES!r}")
