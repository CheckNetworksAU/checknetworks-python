from typing import Literal

PatchTicketBodyStatus = Literal['open', 'resolved']

PATCH_TICKET_BODY_STATUS_VALUES: set[PatchTicketBodyStatus] = { 'open', 'resolved',  }

def check_patch_ticket_body_status(value: str) -> PatchTicketBodyStatus:
    if value in PATCH_TICKET_BODY_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PATCH_TICKET_BODY_STATUS_VALUES!r}")
