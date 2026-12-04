from typing import Literal

AccountServiceDegradationUpdatesItemKind = Literal['opened', 'resolved', 'updated']

ACCOUNT_SERVICE_DEGRADATION_UPDATES_ITEM_KIND_VALUES: set[AccountServiceDegradationUpdatesItemKind] = { 'opened', 'resolved', 'updated',  }

def check_account_service_degradation_updates_item_kind(value: str) -> AccountServiceDegradationUpdatesItemKind:
    if value in ACCOUNT_SERVICE_DEGRADATION_UPDATES_ITEM_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ACCOUNT_SERVICE_DEGRADATION_UPDATES_ITEM_KIND_VALUES!r}")
