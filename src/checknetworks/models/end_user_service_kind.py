from typing import Literal

EndUserServiceKind = Literal['dataService', 'faxPlan', 'hostedPbx', 'number', 'other', 'residentialLine', 'teamsDirectRouting', 'transitService', 'trunk', 'voiceApplication', 'vpnUser']

END_USER_SERVICE_KIND_VALUES: set[EndUserServiceKind] = { 'dataService', 'faxPlan', 'hostedPbx', 'number', 'other', 'residentialLine', 'teamsDirectRouting', 'transitService', 'trunk', 'voiceApplication', 'vpnUser',  }

def check_end_user_service_kind(value: str) -> EndUserServiceKind:
    if value in END_USER_SERVICE_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_SERVICE_KIND_VALUES!r}")
