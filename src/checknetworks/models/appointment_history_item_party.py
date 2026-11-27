from typing import Literal

AppointmentHistoryItemParty = Literal['CHECK-NETWORKS', 'END-USER', 'NBN', 'OTHER', 'WHOLESALE-PARTNER']

APPOINTMENT_HISTORY_ITEM_PARTY_VALUES: set[AppointmentHistoryItemParty] = { 'CHECK-NETWORKS', 'END-USER', 'NBN', 'OTHER', 'WHOLESALE-PARTNER',  }

def check_appointment_history_item_party(value: str) -> AppointmentHistoryItemParty:
    if value in APPOINTMENT_HISTORY_ITEM_PARTY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {APPOINTMENT_HISTORY_ITEM_PARTY_VALUES!r}")
