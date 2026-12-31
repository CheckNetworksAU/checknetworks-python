from typing import Literal

ListChargesServiceType = Literal['colocation_service', 'data_service', 'fax_plan', 'number', 'port', 'residential_line', 'teams_direct_routing', 'transit_service', 'trunk', 'voice_application', 'vpn_group', 'vpn_user']

LIST_CHARGES_SERVICE_TYPE_VALUES: set[ListChargesServiceType] = { 'colocation_service', 'data_service', 'fax_plan', 'number', 'port', 'residential_line', 'teams_direct_routing', 'transit_service', 'trunk', 'voice_application', 'vpn_group', 'vpn_user',  }

def check_list_charges_service_type(value: str) -> ListChargesServiceType:
    if value in LIST_CHARGES_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_CHARGES_SERVICE_TYPE_VALUES!r}")
