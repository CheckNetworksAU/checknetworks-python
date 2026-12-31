from typing import Literal

TicketCreateRequestRelatedServiceType0Type = Literal['colocation_service', 'data', 'fax_plan', 'hosted_pbx', 'interconnect', 'invoice', 'number', 'private_network', 'residential_line', 'teams_direct_routing', 'transit_service', 'trunk', 'voice_application', 'vpn_group', 'vpn_user']

TICKET_CREATE_REQUEST_RELATED_SERVICE_TYPE_0_TYPE_VALUES: set[TicketCreateRequestRelatedServiceType0Type] = { 'colocation_service', 'data', 'fax_plan', 'hosted_pbx', 'interconnect', 'invoice', 'number', 'private_network', 'residential_line', 'teams_direct_routing', 'transit_service', 'trunk', 'voice_application', 'vpn_group', 'vpn_user',  }

def check_ticket_create_request_related_service_type_0_type(value: str) -> TicketCreateRequestRelatedServiceType0Type:
    if value in TICKET_CREATE_REQUEST_RELATED_SERVICE_TYPE_0_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TICKET_CREATE_REQUEST_RELATED_SERVICE_TYPE_0_TYPE_VALUES!r}")
