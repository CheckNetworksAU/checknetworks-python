from typing import Literal

OneOffChargeServiceTypeType3Type1 = Literal['colocation_service', 'data_service', 'fax_plan', 'number', 'port', 'residential_line', 'teams_direct_routing', 'transit_service', 'trunk', 'voice_application', 'vpn_group', 'vpn_user']

ONE_OFF_CHARGE_SERVICE_TYPE_TYPE_3_TYPE_1_VALUES: set[OneOffChargeServiceTypeType3Type1] = { 'colocation_service', 'data_service', 'fax_plan', 'number', 'port', 'residential_line', 'teams_direct_routing', 'transit_service', 'trunk', 'voice_application', 'vpn_group', 'vpn_user',  }

def check_one_off_charge_service_type_type_3_type_1(value: str) -> OneOffChargeServiceTypeType3Type1:
    if value in ONE_OFF_CHARGE_SERVICE_TYPE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ONE_OFF_CHARGE_SERVICE_TYPE_TYPE_3_TYPE_1_VALUES!r}")
