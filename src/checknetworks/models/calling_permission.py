from typing import Literal

CallingPermission = Literal['AU13', 'AUEmergency', 'AUFreecall', 'AUMobile', 'AUNational', 'International', 'NZMobile', 'NZNational']

CALLING_PERMISSION_VALUES: set[CallingPermission] = { 'AU13', 'AUEmergency', 'AUFreecall', 'AUMobile', 'AUNational', 'International', 'NZMobile', 'NZNational',  }

def check_calling_permission(value: str) -> CallingPermission:
    if value in CALLING_PERMISSION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CALLING_PERMISSION_VALUES!r}")
