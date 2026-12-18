from typing import Literal

UpdateTeamsDirectRoutingResponse200CallingPermissionsKeptItem = Literal['AUEmergency', 'AUFreecall']

UPDATE_TEAMS_DIRECT_ROUTING_RESPONSE_200_CALLING_PERMISSIONS_KEPT_ITEM_VALUES: set[UpdateTeamsDirectRoutingResponse200CallingPermissionsKeptItem] = { 'AUEmergency', 'AUFreecall',  }

def check_update_teams_direct_routing_response_200_calling_permissions_kept_item(value: str) -> UpdateTeamsDirectRoutingResponse200CallingPermissionsKeptItem:
    if value in UPDATE_TEAMS_DIRECT_ROUTING_RESPONSE_200_CALLING_PERMISSIONS_KEPT_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_TEAMS_DIRECT_ROUTING_RESPONSE_200_CALLING_PERMISSIONS_KEPT_ITEM_VALUES!r}")
